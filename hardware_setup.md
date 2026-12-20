# Hardware setup checklist

This project does not assume a particular motor driver or LiDAR model.

## Raspberry Pi 5

- Use Raspberry Pi OS 64-bit and a stable power supply suitable for the Pi and peripherals.
- Keep motor power electrically separate from the Pi supply; use a common ground only as required by the driver design.
- Never power motors directly from GPIO pins.
- Use proper level shifting and protection for interfaces that are not 3.3 V tolerant.

## Camera

The current adapter uses OpenCV `VideoCapture`. A USB camera is usually exposed as
`/dev/video0`. Raspberry Pi camera support may require a V4L2-compatible setup or
a different Picamera2 adapter.

## LiDAR

Before enabling LiDAR, identify its exact make/model and communication protocol.
Implement packet validation, angle filtering, invalid-reading handling and unit
conversion in `lidar.py`. A single front-distance value is only a minimal
prototype input, not a complete mapping system.

## Motors

Before implementing `motors.py`, record the motor driver model, wiring, PWM
frequency, direction logic, encoder details and emergency-stop arrangement.
Bench-test with wheels raised. Keep `motors.enabled: false` until verified.
