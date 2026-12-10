import cv2
import numpy as np

from ultralytics import YOLO

from app.vision.pose_detector import PoseDetector
from app.vision.height_estimator import HeightEstimator


class MeasurementService:

    def __init__(self):

        self.model = YOLO(
            "yolov8n.pt"
        )

        self.pose_detector = PoseDetector()

        self.estimator = HeightEstimator()

    def measure(
        self,
        image_bytes,
        known_height_cm
    ):

        print("=== START MEASUREMENT ===")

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

        result = self.model(
            image
        )[0]

        persons = []

        for box in result.boxes:

            cls = int(
                box.cls[0]
            )

            if cls != 0:
                continue

            x1, y1, x2, y2 = map(
                int,
                box.xyxy[0]
            )

            area = (
                (x2 - x1)
                *
                (y2 - y1)
            )

            persons.append({
                "area": area,
                "x1": x1,
                "y1": y1,
                "x2": x2,
                "y2": y2
            })

        if len(persons) < 2:
            raise ValueError(
                "На фото должно быть минимум 2 человека"
            )

        persons.sort(
            key=lambda p: p["x1"]
        )

        left_person = persons[0]
        right_person = persons[1]

        crop_left = image[
            left_person["y1"]:left_person["y2"],
            left_person["x1"]:left_person["x2"]
        ]

        left_landmarks = (
            self.pose_detector.detect(
                crop_left
            )
        )

        _, left_height_px = (
            self.estimator.estimate_height(
                left_landmarks,
                crop_left.shape[0]
            )
        )

        crop_right = image[
            right_person["y1"]:right_person["y2"],
            right_person["x1"]:right_person["x2"]
        ]

        right_landmarks = (
            self.pose_detector.detect(
                crop_right
            )
        )

        _, right_height_px = (
            self.estimator.estimate_height(
                right_landmarks,
                crop_right.shape[0]
            )
        )

        estimated_height_cm = (
            right_height_px *
            known_height_cm
        ) / left_height_px

        estimated_height_cm = round(
            estimated_height_cm,
            1
        )

        print(
            "Left height px:",
            left_height_px
        )

        print(
            "Right height px:",
            right_height_px
        )

        print(
            "Estimated height:",
            estimated_height_cm
        )

        print(
            "=== END MEASUREMENT ==="
        )

        return {
            "reference_height": known_height_cm,
            "reference_pixels": left_height_px,
            "target_pixels": right_height_px,
            "height_cm": estimated_height_cm,
            "estimated_height_cm": estimated_height_cm
        }