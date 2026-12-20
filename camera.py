from dataclasses import dataclass
from typing import Any

@dataclass
class CameraFrame:
    image: Any = None
    available: bool = False

class Camera:
    def __init__(self, enabled: bool = False, device: int = 0,
                 width: int = 640, height: int = 480):
        self.enabled = enabled
        self.device = device
        self.width = width
        self.height = height
        self._capture = None

    def start(self):
        if not self.enabled:
            return
        try:
            import cv2
        except ImportError as exc:
            raise RuntimeError("Install opencv-python to use the camera") from exc
        self._capture = cv2.VideoCapture(self.device)
        self._capture.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
        self._capture.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)
        if not self._capture.isOpened():
            raise RuntimeError(f"Could not open camera device {self.device}")

    def read(self) -> CameraFrame:
        if not self.enabled or self._capture is None:
            return CameraFrame()
        ok, frame = self._capture.read()
        return CameraFrame(image=frame if ok else None, available=bool(ok))

    def close(self):
        if self._capture is not None:
            self._capture.release()
            self._capture = None
