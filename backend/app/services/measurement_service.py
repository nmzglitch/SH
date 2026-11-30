import cv2
import numpy as np

from ultralytics import YOLO

from app.vision.pose_detector import (
    PoseDetector
)

from app.vision.calibration import (
    Calibration
)

from app.vision.height_estimator import (
    HeightEstimator
)


class MeasurementService:

    def __init__(self):

        self.model = YOLO(
            "yolov8n.pt"
        )

        self.pose_detector = (
            PoseDetector()
        )

        self.calibration = (
            Calibration()
        )

        self.estimator = (
            HeightEstimator()
        )

    def measure(
        self,
        image_bytes
    ):

        image_array = np.frombuffer(
            image_bytes,
            dtype=np.uint8
        )

        image = cv2.imdecode(
            image_array,
            cv2.IMREAD_COLOR
        )

        if image is None:
            raise ValueError(
                "Corrupted image"
            )

        cm_per_pixel = (
            self.calibration
            .calculate_scale(image)
        )

        result = self.model(
            image
        )[0]

        person_box = None
        best_area = 0

        for box in result.boxes:

            cls = int(box.cls[0])

            if cls != 0:
                continue

            x1, y1, x2, y2 = map(
                int,
                box.xyxy[0]
            )

            area = (
                x2 - x1
            ) * (
                y2 - y1
            )

            if area > best_area:

                best_area = area

                person_box = (
                    x1,
                    y1,
                    x2,
                    y2
                )

        if person_box is None:
            raise ValueError(
                "Person not found"
            )

        x1, y1, x2, y2 = person_box

        crop = image[
            y1:y2,
            x1:x2
        ]

        landmarks = (
            self.pose_detector
            .detect(crop)
        )

        self.estimator.validate_landmarks(
            landmarks
        )

        # Рост по bbox YOLO

        height_px = y2 - y1

        height_cm = (
            height_px *
            cm_per_pixel
        )

        return {
            "height_cm":
                round(height_cm, 1),

            "height_pixels":
                int(height_px),

            "calibration_method":
                "aruco_yolo"
        }