import cv2
import mediapipe as mp


class PoseDetector:

    def __init__(self):

        self.mp_pose = (
            mp.solutions.pose
        )

        self.pose = (
            self.mp_pose.Pose(
                static_image_mode=True,
                model_complexity=1,
                min_detection_confidence=0.5
            )
        )

    def detect(
        self,
        image
    ):

        rgb = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2RGB
        )

        result = (
            self.pose.process(rgb)
        )

        if result.pose_landmarks is None:
            raise ValueError(
                "Pose not detected"
            )

        return (
            result
            .pose_landmarks
            .landmark
        )