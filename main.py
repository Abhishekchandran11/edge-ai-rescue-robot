import argparse
import time
import threading
import uvicorn

from rescue_robot.config import load_config
from rescue_robot.camera import Camera
from rescue_robot.detection import ObjectDetector
from rescue_robot.lidar import Lidar
from rescue_robot.motors import MotorController
from rescue_robot.navigation import decide
from rescue_robot.api import create_app

def run(simulate: bool = False):
    cfg = load_config()
    cam_cfg, det_cfg = cfg.get("camera", {}), cfg.get("detector", {})
    lidar_cfg, motor_cfg = cfg.get("lidar", {}), cfg.get("motors", {})
    api_cfg = cfg.get("api", {})

    camera = Camera(False if simulate else cam_cfg.get("enabled", False),
                    cam_cfg.get("device", 0), cam_cfg.get("width", 640),
                    cam_cfg.get("height", 480))
    detector = ObjectDetector(False if simulate else det_cfg.get("enabled", False),
                              det_cfg.get("model_path", "yolo11n.pt"),
                              det_cfg.get("confidence", 0.45))
    lidar = Lidar(False if simulate else lidar_cfg.get("enabled", False),
                   lidar_cfg.get("port", ""), lidar_cfg.get("baudrate", 115200))
    motors = MotorController(False if simulate else motor_cfg.get("enabled", False),
                             "simulation" if simulate else motor_cfg.get("backend", "simulation"))

    state = {"mode": "simulation" if simulate else "hardware",
             "navigation": "STARTING", "detections": [], "front_distance_m": None,
             "motor_command": {"left": 0.0, "right": 0.0}}
    app = create_app(state)
    host = api_cfg.get("host", "127.0.0.1")
    port = int(api_cfg.get("port", 8000))
    server = threading.Thread(target=lambda: uvicorn.run(app, host=host, port=port),
                              daemon=True)
    server.start()

    camera.start()
    print(f"Status API: http://{host}:{port}/status")
    try:
        while True:
            frame = camera.read()
            detections = detector.detect(frame.image) if frame.available else []
            # No fabricated range data: until a sensor-specific parser is installed,
            # the navigation policy sees 'unknown' and remains stopped.
            reading = lidar.read()
            decision = decide(
                reading.front_distance_m,
                float(lidar_cfg.get("min_obstacle_distance_m", 0.60)),
                bool(motor_cfg.get("enabled", False)) and not simulate
            )
            command = motors.drive(decision.left, decision.right)
            state.update({
                "navigation": decision.state,
                "reason": decision.reason,
                "detections": detections,
                "front_distance_m": reading.front_distance_m,
                "motor_command": {"left": command.left, "right": command.right}
            })
            time.sleep(1.0 / max(1, int(cfg.get("robot", {}).get("loop_hz", 5))))
    except KeyboardInterrupt:
        print("Stopping robot...")
    finally:
        motors.stop()
        camera.close()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--simulate", action="store_true",
                        help="Run with all hardware disabled")
    args = parser.parse_args()
    run(simulate=args.simulate)

if __name__ == "__main__":
    main()
