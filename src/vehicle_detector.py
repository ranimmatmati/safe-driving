
from ultralytics import YOLO
import torch

from config import VEHICLE_MODEL_PATH, VEHICLE_CLASSES


class VehicleDetector:

    def __init__(self, confidence=0.40, image_size=640):

        self.confidence = confidence
        self.image_size = image_size

        # Automatically select GPU or CPU
        self.device = 0 if torch.cuda.is_available() else "cpu"

        # Load the trained YOLO model
        self.model = YOLO(str(VEHICLE_MODEL_PATH))

        print(f"Vehicle detector loaded on: {self.device}")

    def detect(self, frame):

        results = self.model.predict(
            source=frame,
            conf=self.confidence,
            imgsz=self.image_size,
            classes=list(VEHICLE_CLASSES.keys()),
            device=self.device,
            verbose=False
        )

        detections = []

        for box in results[0].boxes:

            class_id = int(box.cls[0])

            detection = {
                "class_id": class_id,
                "label": VEHICLE_CLASSES[class_id],
                "confidence": float(box.conf[0]),
                "bbox": box.xyxy[0].tolist()
            }

            detections.append(detection)

        return detections
