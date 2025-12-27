# AVR AMD Detector (YAMNet-based)

This is a **ready-to-run, Dockerized, CPU-only** Answering Machine Detection (AMD) microservice
designed for telephony/AVR systems.

## Features
- Real-time audio streaming API
- YAMNet-based audio ML inference
- Hard timeout & concurrency limits
- Docker-ready (no client data required)
- Portfolio-safe demo architecture

## Run (Docker)
```bash
docker compose -f docker/docker-compose.yml up --build
```

## Test
```bash
python tests/simulate_call.py
```

Then open:
http://localhost:8080/docs
