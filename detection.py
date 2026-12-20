class ObjectDetector:
    def __init__(self, enabled: bool = False, model_path: str = "yolo11n.pt",
                 confidence: float = 0.45):
        self.enabled = enabled
        self.model = None
        self.confidence = confidence
        if enabled:
            try:
                from ultralytics import YOLO
            except ImportError as exc:
                raise RuntimeError("Install ultralytics to enable object detection") from exc
            self.model = YOLO(model_path)

    def detect(self, frame):
        if not self.enabled or self.model is None or frame is None:
            return []
        results = self.model.predict(frame, conf=self.confidence, verbose=False)
        detections = []
        for result in results:
            names = result.names
            for box in result.boxes:
                cls_id = int(box.cls.item())
                detections.append({
                    "label": names.get(cls_id, str(cls_id)),
                    "confidence": float(box.conf.item()),
                    "xyxy": [float(v) for v in box.xyxy[0].tolist()],
                })
        return detections
