#!/usr/bin/env python3
"""Container entrypoint: calibrate the camera on startup, apply the result, then run the proxy.

Set CALIBRATE_ON_START=0 to skip calibration and start the command directly.
A failed calibration is logged and the proxy starts with the existing config
instead of exiting, so a container restart loop never retries camera credentials.
"""
import json
import os
import shlex
import subprocess
import sys
import time
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
LOG_PREFIX = '[entrypoint]'


def log(message):
    """Write a prefixed line to stderr immediately."""
    print('%s %s' % (LOG_PREFIX, message), file=sys.stderr, flush=True)


def enabled(value):
    """Return True unless value looks like an explicit false/off value."""
    return str(value).strip().lower() not in ('', '0', 'false', 'no', 'off')


def select_config(env):
    """Use CONFIG_FILE when it is a readable file, otherwise fall back to config.example.json.

    Updates env['CONFIG_FILE'] when the fallback is selected.

    Returns:
        Path: the selected config path.
    """
    configured = Path(env.get('CONFIG_FILE', '/app/config.json'))
    if configured.is_file():
        return configured
    fallback = Path(env.get('CONFIG_FALLBACK_FILE', str(APP_DIR / 'config.example.json')))
    if fallback.is_file():
        log('config %s not found; using %s' % (configured, fallback))
        env['CONFIG_FILE'] = str(fallback)
        return fallback
    log('config %s not found and fallback %s is missing' % (configured, fallback))
    return configured


def ensure_writable_dir(path):
    """Create path if needed and verify a file can be written inside it.

    Returns:
        bool: True when the directory is writable, False on OSError.
    """
    path = Path(path)
    try:
        path.mkdir(parents=True, exist_ok=True)
        probe = path / ('.write-test-%s' % os.getpid())
        probe.write_bytes(b'')
        probe.unlink()
        return True
    except OSError:
        return False


def calibration_dir(env):
    """Pick a writable calibration directory, falling back to /tmp when /state is unavailable.

    Returns:
        Path or None: the writable directory, or None if neither option is writable.
    """
    requested = Path(env.get('CALIBRATION_DIR', '/state/calibration'))
    if ensure_writable_dir(requested):
        return requested
    fallback = Path(env.get('CALIBRATION_FALLBACK_DIR', '/tmp/ptz4frigate/calibration'))
    if ensure_writable_dir(fallback):
        log('calibration dir %s is not writable; using %s' % (requested, fallback))
        return fallback
    log('calibration dir %s is not writable and fallback %s failed' % (requested, fallback))
    return None


def calibration_command(env, out_path, report_prefix):
    """Build the calibrate.py command from container environment variables.

    Raises:
        KeyError: if a required camera variable is missing.
    """
    args = [
        sys.executable, str(APP_DIR / 'calibrate.py'),
        '--onvif-url', env['CAMERA_URL'],
        '--user', env.get('CAMERA_USER', 'admin'),
        '--password-env', env.get('CALIBRATE_PASSWORD_ENV', 'CAMERA_PASSWORD'),
    ]
    profile = env.get('CALIBRATE_PROFILE', '').strip()
    if profile:
        args += ['--profile', profile]
    snapshot_url = env.get('CALIBRATE_SNAPSHOT_URL', '').strip()
    rtsp_url = env.get('CALIBRATE_RTSP_URL', '').strip()
    if snapshot_url:
        args += ['--snapshot-url', snapshot_url]
    elif rtsp_url:
        args += ['--rtsp-url', rtsp_url]
    return_preset = env.get('CALIBRATE_RETURN_PRESET', '').strip()
    if return_preset:
        args += ['--return-preset', return_preset]
    extra = env.get('CALIBRATE_ARGS', '').strip()
    if extra:
        args += shlex.split(extra)
    # Keep our output paths authoritative even if CALIBRATE_ARGS contains --out.
    args += ['--out', str(out_path), '--report-prefix', str(report_prefix)]
    return args


def recover_home_preset(env, returncode):
    """After a calibration error, wait then send the camera to its home preset.

    Auth failures (exit code 3) are never retried, matching calibrate.py's safety
    rule. Delay, preset token and enable/disable are configurable by environment.
    """
    if returncode == 3:
        log('calibration had an auth failure; skipping home preset to avoid retrying credentials')
        return
    if not enabled(env.get('CALIBRATE_RECOVER_HOME', '1')):
        return
    try:
        delay = float(env.get('CALIBRATE_HOME_DELAY', '30'))
    except ValueError:
        delay = 30.0
    if delay > 0:
        log('waiting %gs before moving camera to home preset' % delay)
        time.sleep(delay)
    token = (env.get('CALIBRATE_HOME_PRESET', '').strip()
             or env.get('CALIBRATE_RETURN_PRESET', '').strip()
             or 'home')
    profile = env.get('CALIBRATE_PROFILE', '').strip() or 'profile_1'
    password = env.get(env.get('CALIBRATE_PASSWORD_ENV', 'CAMERA_PASSWORD'), '')
    try:
        import calibrate
        client = calibrate.OnvifClient(
            env['CAMERA_URL'], env.get('CAMERA_USER', 'admin'), password, profile,
            min_interval=0, timeout=10)
        if profile == 'auto':
            tokens = client.get_profiles()
            if not tokens:
                raise RuntimeError('GetProfiles returned no profile')
            client.profile = tokens[0]
        client.goto_preset(token)
    except Exception as exc:
        log('home preset %s failed: %s' % (token, exc))
        return
    log('moved camera to home preset %s' % token)


def apply_fragment(base_path, fragment_path, runtime_path):
    """Merge a calibration fragment into the base config and write runtime_path atomically.

    Returns:
        Path: runtime_path on success.

    Raises:
        Exception: if the base config or fragment is invalid or cannot be written.
    """
    import schema
    base = json.loads(Path(base_path).read_text())
    fragment = json.loads(Path(fragment_path).read_text())
    merged = schema.apply_calibration(base, fragment)
    runtime_path = Path(runtime_path)
    tmp_path = runtime_path.with_name(runtime_path.name + '.tmp')
    try:
        tmp_path.write_text(json.dumps(merged, indent=2, allow_nan=False) + '\n')
        os.replace(tmp_path, runtime_path)
    finally:
        try:
            tmp_path.unlink()
        except FileNotFoundError:
            pass
    return runtime_path


def run_calibration(env):
    """Run calibrate.py on startup and point CONFIG_FILE at the merged config on success.

    Side effects: writes calibration output under CALIBRATION_DIR (default
    /state/calibration, or /tmp/ptz4frigate/calibration when that is not
    writable); updates env['CONFIG_FILE'] only when calibration and merge both
    succeed. Failures are logged and left non-fatal.
    """
    cal_dir = calibration_dir(env)
    if cal_dir is None:
        log('no writable calibration directory; continuing without calibration')
        return
    out_path = cal_dir / 'calibration_fragment.json'
    report_prefix = cal_dir / 'calibration_report'
    for stale in (out_path, Path(str(report_prefix) + '.json'), Path(str(report_prefix) + '.md')):
        try:
            stale.unlink()
        except FileNotFoundError:
            pass
        except OSError as exc:
            log('cannot remove stale calibration file %s: %s' % (stale, exc))
    try:
        command = calibration_command(env, out_path, report_prefix)
    except KeyError as exc:
        log('cannot calibrate: missing environment variable %s' % exc)
        return
    log('running calibration: %s' % ' '.join(shlex.quote(a) for a in command))
    try:
        result = subprocess.run(command, cwd=str(APP_DIR), env=env)
    except OSError as exc:
        log('calibration could not start: %s; continuing with existing config' % exc)
        return
    if result.returncode != 0:
        log('calibration failed (exit %s); continuing with existing config' % result.returncode)
        recover_home_preset(env, result.returncode)
        return
    if not out_path.is_file():
        log('calibration produced no fragment at %s; continuing with existing config' % out_path)
        return
    base_path = env.get('CONFIG_FILE', '/app/config.json')
    runtime_path = Path(env.get('CALIBRATED_CONFIG_FILE', str(cal_dir.parent / 'config.json')))
    try:
        apply_fragment(base_path, out_path, runtime_path)
    except Exception as exc:
        log('could not apply calibration to %s: %s; continuing with existing config' % (base_path, exc))
        return
    env['CONFIG_FILE'] = str(runtime_path)
    log('applied calibration to %s' % runtime_path)


def main():
    """Run startup calibration if enabled, then exec the container command."""
    env = dict(os.environ)
    select_config(env)
    if enabled(env.get('CALIBRATE_ON_START', '1')):
        run_calibration(env)
    command = sys.argv[1:] or [sys.executable, str(APP_DIR / 'proxy.py')]
    log('starting: %s' % ' '.join(shlex.quote(a) for a in command))
    try:
        os.execvpe(command[0], command, env)
    except OSError as exc:
        log('failed to start %s: %s' % (command[0], exc))
        sys.exit(127)


if __name__ == '__main__':
    main()
