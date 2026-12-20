# Edge AI-Based Autonomous Inspection and Response Robot

A GitHub-ready **starter implementation** for a Raspberry Pi 5 robot intended for
post-disaster inspection and situational awareness. It combines camera capture,
optional YOLO detection, a LiDAR interface, a simple obstacle-aware navigation
policy, and a lightweight monitoring API.

> **Important:** This is a starter scaffold, not the original code from your team
> and not a validated life-safety system. Hardware-specific motor and LiDAR
> adapters are intentionally isolated. Test in simulation and on a raised,
> low-speed test rig before fitting wheels or operating near people.

## Features

- Camera capture using OpenCV (USB camera or Pi camera exposed through V4L2).
- Optional Ultralytics YOLO inference.
- Generic serial LiDAR parser interface (configure it for your exact sensor protocol).
- Safe-stop-first navigation policy.
- Motor-driver interface with a simulation backend by default.
- FastAPI status endpoint.
- Unit tests for the navigation policy.

## Repository layout

```text
edge_ai_rescue_robot/
├── config/
│   └── robot.yaml
├── docs/
│   └── hardware_setup.md
├── src/rescue_robot/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── camera.py
│   ├── detection.py
│   ├── lidar.py
│   ├── navigation.py
│   ├── motors.py
│   └── api.py
├── tests/
│   └── test_navigation.py
├── .gitignore
├── requirements.txt
└── pyproject.toml
```

## Quick start (simulation mode)

Python 3.10+ recommended.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Raspberry Pi / Linux:
source .venv/bin/activate

pip install -r requirements.txt
pip install -e .
python -m rescue_robot.main --simulate
```

In another terminal:

```bash
curl http://127.0.0.1:8000/status
```

Run tests:

```bash
pytest
```

## Camera and detection

Install the optional detector dependencies separately:

```bash
pip install opencv-python ultralytics
```

Set `camera.enabled: true` and `detector.enabled: true` in `config/robot.yaml`.
The default model path is `yolo11n.pt`; use a model you are licensed to use and
downloaded locally. On a Raspberry Pi, performance depends heavily on model,
resolution, cooling and acceleration hardware.

## Before connecting real hardware

1. Identify the exact motor driver, motor voltage/current, encoder wiring and LiDAR model.
2. Implement and bench-test the corresponding adapter in `motors.py` / `lidar.py`.
3. Keep `motors.enabled: false` until the adapter is verified.
4. Test with wheels lifted, an accessible physical power cutoff, and a spotter.
5. Do not use this robot as the sole basis for rescue, medical or structural-safety decisions.

## GitHub publishing

Create a new public repository named `edge-ai-rescue-robot`, review the code with
your teammates/guide, remove credentials and private information, then upload
this folder. Add your actual hardware details and project photos only with team
permission. Mark the project as **in development** until real-hardware tests are
complete.
