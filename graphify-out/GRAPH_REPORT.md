# Graph Report - ptz4frigate  (2027-01-01)

## Corpus Check
- Corpus is ~45,559 words - fits in a single context window. You may not need a graph.

## Summary
- 1243 nodes · 2298 edges · 66 communities (27 shown, 39 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 62 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Calibration Run Orchestration
- Motion Policy and Calibration
- SOAP Envelopes and Faults
- XML Parsing and Scripted Responses
- Runtime Dependencies and Proxy Server
- ONVIF Client Operations
- HTTP Server Handler
- Calibration Table Fitting
- Container Environment Configuration
- Testing Imports and Virtual Clock
- WS-Security Digest Tests
- GitHub Image Publishing
- Simulated Camera Config and Continuous Tests
- Proxy Move Handling Tests
- Continuous Pulse Worker Tests
- Calibration Options and Results
- Full Calibration Integration Tests
- Authentication Fault Detection Tests
- Zoom Level Calibration Tests
- Simulator Motion Timing Tests
- Tapo C500 Field Notes
- Calibration Reports and Settle Fitting
- Container Startup Entrypoint
- Simulated Axis Motion Model
- Speed Stripping and Timing Tests
- Frigate Configuration Snippet
- Calibration Safety Contract Tests
- Offline Server and CLI Tests
- Pulse Harness Tests
- Proxy Auth and Stop Errors
- Upstream Priority Gate Tests
- Snapshot Frame Sources
- Tests Workflow Configuration
- Proxy Pulse Planning
- Namespace XML Builder
- Continuous Calibration Fit Tests
- Zero Move Handling Tests
- Simulator Frame Source Tests
- Calibration CLI and Run Entry
- Proxy SOAP Request Handling
- Simulated Camera ONVIF Endpoints
- Frame Source Abstractions
- Calibration Documentation Concepts
- Proxy Move Translation and Zoom
- Live Model Interpolation
- Clock Implementations
- Image Shift Measurement
- README Architecture and Options
- XML Namespace Serialization
- No-Redirect Transport Tests
- Tapo C500 Regression Tests
- Simulator Faults and Presets
- Scripted Camera HTTP Handler
- Simulator Calibration Curves
- Calibration Runtime Contracts Tests
- Signed Velocity Tests
- Noisy Axis Deadband Tests
- Base Proxy Test Fixture

## God Nodes (most connected - your core abstractions)
1. `q()` - 50 edges
2. `parse()` - 35 edges
3. `SimCamera` - 31 edges
4. `serialize()` - 30 edges
5. `soap()` - 29 edges
6. `fov_move()` - 29 edges
7. `Proxy` - 27 edges
8. `run_sim()` - 27 edges
9. `SimConfig` - 25 edges
10. `local()` - 24 edges

## Surprising Connections (you probably didn't know these)
- `Bounded Horizontal Velocity Lead` --semantically_similar_to--> `Frigate Velocity Prediction via movement_weights`  [INFERRED] [semantically similar]
  frigate-patch/README.md → examples/tapo-c500-NOTES.md
- `flaky()` --calls--> `CalibrationError`  [EXTRACTED]
  tests/test_calibrate.py → calibrate.py
- `SimulatorDynamicsTests` --uses--> `VirtualClock`  [INFERRED]
  tests/test_simulator.py → clocks.py
- `open()` --calls--> `parse()`  [EXTRACTED]
  tests/test_robustness.py → proxy.py
- `envelope()` --indirect_call--> `soap()`  [INFERRED]
  tests/test_wsse.py → proxy.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Camera Calibration and Proxy Integration Pipeline** — calibrate, calibration_orb_ransac_shift, calibration_settle_detection, calibration_continuous_measurement, readme_onvif_soap_proxy, readme_schema_v2_migration [INFERRED 0.85]
- **Authentication Lockout Avoidance Across Tools** — readme_auth_latching, calibration_safety_rules, calibration_cleanup_guarantees, examples_tapo_c500_notes_login_lockout, readme_security_model [EXTRACTED 1.00]
- **Close-range Autotrack Problem and Patch Fix** — examples_tapo_c500_notes_close_range_limits, frigate_patch_readme_close_range_patch, frigate_patch_readme_aim_point_head, frigate_patch_readme_lead_velocity, frigate_patch_readme_edge_rule, frigate_patch_readme_dead_band, frigate_patch_readme_id_switch, frigate_patch_readme_chase_pan [EXTRACTED 1.00]

## Communities (66 total, 39 thin omitted)

### Community 0 - "Calibration Run Orchestration"
Cohesion: 0.05
Nodes (10): CalibrationError, Calibrator, count_keypoints(), estimate_shift(), frame_motion(), _gray(), phase_shift(), _RelativeUnsupported (+2 more)

### Community 1 - "Motion Policy and Calibration"
Cohesion: 0.05
Nodes (18): build_report(), actuate(), lookup(), translate(), validate_config(), apply_calibration(), axis_model(), boolean() (+10 more)

### Community 2 - "SOAP Envelopes and Faults"
Cohesion: 0.05
Nodes (9): fault_envelope(), serialize(), sign(), soap(), auth_fault(), UnauthenticatedClockTests, open(), XmlTests (+1 more)

### Community 3 - "XML Parsing and Scripted Responses"
Cohesion: 0.08
Nodes (6): parse(), q(), response(), moving(), Tests, status()

### Community 4 - "Runtime Dependencies and Proxy Server"
Cohesion: 0.09
Nodes (6): main(), NsElement, ScriptedCamera, SimulatorTransport, runtime(), request()

### Community 5 - "ONVIF Client Operations"
Cohesion: 0.06
Nodes (5): NodeInfo, OnvifClient, OnvifFault, SafetyError, Status

### Community 6 - "HTTP Server Handler"
Cohesion: 0.05
Nodes (4): BoundedServer, Handler, ConcurrencyTests, _socket()

### Community 7 - "Calibration Table Fitting"
Cohesion: 0.07
Nodes (10): build_axis(), collapse_plateau(), isotonic(), _trim_side(), MeasurementTests, DeadbandRuleTests, PlateauTests, recs() (+2 more)

### Community 8 - "Container Environment Configuration"
Cohesion: 0.05
Nodes (40): AUTH_LATCH_FILE, CALIBRATE_ARGS, CALIBRATE_ON_START, CALIBRATE_PROFILE, CALIBRATE_RETURN_PRESET, CALIBRATE_RTSP_URL, CALIBRATE_SNAPSHOT_URL, CAMERA_PASSWORD (+32 more)

### Community 9 - "Testing Imports and Virtual Clock"
Cohesion: 0.06
Nodes (6): VirtualClock, _Handler, main(), make_scene(), noise_bank(), SimServer

### Community 10 - "WS-Security Digest Tests"
Cohesion: 0.12
Nodes (5): verify_wsse(), digest_for(), envelope(), iso(), WsseTests

### Community 11 - "GitHub Image Publishing"
Cohesion: 0.07
Nodes (29): concurrency, cancel-in-progress, group, jobs, publish, name, on, push (+21 more)

### Community 12 - "Simulated Camera Config and Continuous Tests"
Cohesion: 0.09
Nodes (6): c500_profile(), SimConfig, ContinuousTests, run_sim(), SafetyTests, ZoomTests

### Community 17 - "Authentication Fault Detection Tests"
Cohesion: 0.11
Nodes (5): auth_failure(), fault_codes(), resolve(), walk(), AuthDetectionTests

### Community 19 - "Simulator Motion Timing Tests"
Cohesion: 0.17
Nodes (4): ask(), cont(), position(), SimulatorDynamicsTests

### Community 20 - "Tapo C500 Field Notes"
Cohesion: 0.16
Nodes (15): Tapo C500 Field Notes, C500 Inverted Tilt Axis, Frigate IoU < 0.2 Reacquire Test, C500 Pan-then-Tilt Sequential Execution, Frigate Velocity Prediction via movement_weights, Aim Point Near Head for Near Targets, Chase Pan After Edge Loss, Close-range Autotrack Patch (+7 more)

### Community 21 - "Calibration Reports and Settle Fitting"
Cohesion: 0.13
Nodes (9): Camera Report Issue Template, _f(), fit_settle(), markdown_report(), normalise(), _pct(), Settled, Adding a Camera Workflow (+1 more)

### Community 22 - "Container Startup Entrypoint"
Cohesion: 0.19
Nodes (6): apply_fragment(), calibration_command(), enabled(), log(), main(), run_calibration()

### Community 25 - "Frigate Configuration Snippet"
Cohesion: 0.12
Nodes (16): calibrate_on_startup, enabled, required_zones, return_preset, timeout, track, zooming, onvif (+8 more)

### Community 26 - "Calibration Safety Contract Tests"
Cohesion: 0.15
Nodes (3): Rec, SafetyContracts, do_move()

### Community 29 - "Proxy Auth and Stop Errors"
Cohesion: 0.14
Nodes (3): AuthError, Busy, UpstreamRejected

### Community 31 - "Snapshot Frame Sources"
Cohesion: 0.15
Nodes (4): AuthAbort, _decode(), HttpSnapshotSource, OnvifSnapshotSource

### Community 32 - "Tests Workflow Configuration"
Cohesion: 0.14
Nodes (13): jobs, unittest, name, on, pull_request, push, name, run (+5 more)

### Community 38 - "Calibration CLI and Run Entry"
Cohesion: 0.20
Nodes (3): main(), parse_args(), run()

### Community 44 - "Calibration Documentation Concepts"
Cohesion: 0.24
Nodes (7): Continuous Mode Measurement (units_per_second, latency_s), Auto-calibration Guide (CALIBRATION.md), ORB + RANSAC Homography Image Shift Measurement, Settle Detection via Frame Difference, simcam.py Simulated ONVIF Camera, Per-zoom Ladder Measurement, Tapo 30-minute Login Lockout

### Community 50 - "README Architecture and Options"
Cohesion: 0.36
Nodes (6): C500 Rejects Zero RelativeMove (HTTP 400), Continuous Relative Mode, ONVIF SOAP Proxy for FOV TranslationSpace, ptz4frigate README, Configuration v2 and Migration (schema.py), Per-zoom Calibration Levels

### Community 51 - "XML Namespace Serialization"
Cohesion: 0.29
Nodes (5): _escape(), _split(), _write(), prefix_for(), qualified()

## Knowledge Gaps
- **4 isolated node(s):** `ORB + RANSAC Homography Image Shift Measurement`, `Settle Detection via Frame Difference`, `Per-zoom Ladder Measurement`, `Chase Pan After Edge Loss`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 624 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **39 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SimCamera` connect `Simulated Camera ONVIF Endpoints` to `Testing Imports and Virtual Clock`, `Simulator Frame Source Tests`, `Simulator Motion Command Handlers`, `Clock Implementations`, `Simulation SOAP Request Handling`, `Simulator Faults and Presets`, `Simulator Calibration Curves`, `Simulator Relative Move Handling`, `Simulator Frame Rendering`, `Simulated Status and Dead Reckoning`?**
  _High betweenness centrality (0.094) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `soap()` (e.g. with `auth_fault()` and `envelope()`) actually correct?**
  _`soap()` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ORB + RANSAC Homography Image Shift Measurement`, `Settle Detection via Frame Difference`, `Per-zoom Ladder Measurement` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Calibration Run Orchestration` be split into smaller, more focused modules?**
  _Cohesion score 0.052313883299798795 - nodes in this community are weakly interconnected._
- **Why does `q()` connect `XML Parsing and Scripted Responses` to `SOAP Envelopes and Faults`, `Runtime Dependencies and Proxy Server`, `ONVIF Client Operations`, `WS-Security Digest Tests`, `Proxy Move Handling Tests`, `Continuous Pulse Worker Tests`, `Authentication Fault Detection Tests`, `Simulator Motion Timing Tests`, `Speed Stripping and Timing Tests`, `Proxy Auth and Stop Errors`, `Zero Move Handling Tests`, `Proxy SOAP Request Handling`, `Proxy Pulse Lifecycle`, `Proxy Move Translation and Zoom`, `Simulation SOAP Request Handling`?**
  _High betweenness centrality (0.069) - this node is a cross-community bridge._
- **Should `Motion Policy and Calibration` be split into smaller, more focused modules?**
  _Cohesion score 0.053763440860215055 - nodes in this community are weakly interconnected._
- **Why does `parse()` connect `XML Parsing and Scripted Responses` to `SOAP Envelopes and Faults`, `Runtime Dependencies and Proxy Server`, `ONVIF Client Operations`, `Proxy Move Handling Tests`, `Continuous Pulse Worker Tests`, `Authentication Fault Detection Tests`, `Simulator Motion Timing Tests`, `Proxy Auth and Stop Errors`, `Namespace XML Builder`, `Zero Move Handling Tests`, `Proxy SOAP Request Handling`, `Proxy Pulse Lifecycle`, `Proxy Move Translation and Zoom`, `Simulation SOAP Request Handling`?**
  _High betweenness centrality (0.053) - this node is a cross-community bridge._