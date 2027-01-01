FROM python:3.12-slim
WORKDIR /app
RUN apt-get update \
    && apt-get install -y --no-install-recommends libglib2.0-0 libgomp1 \
    && rm -rf /var/lib/apt/lists/* \
    && pip install --no-cache-dir 'numpy>=1.26,<3' 'opencv-python-headless>=4.9,<5'
COPY proxy.py schema.py motion.py clocks.py verify_readonly.py calibrate.py entrypoint.py config.example.json /app/
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 CALIBRATE_ON_START=1
USER 65534:65534
ENTRYPOINT ["python", "/app/entrypoint.py"]
CMD ["python", "/app/proxy.py"]
