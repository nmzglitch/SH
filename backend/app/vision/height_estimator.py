import mediapipe as mp


class HeightEstimator:

    def validate_landmarks(
        self,
        landmarks
    ):

        nose = landmarks[
            mp.solutions.pose.PoseLandmark.NOSE
        ]

        left_foot = landmarks[
            mp.solutions.pose.PoseLandmark.LEFT_FOOT_INDEX
        ]

        right_foot = landmarks[
            mp.solutions.pose.PoseLandmark.RIGHT_FOOT_INDEX
        ]

        if nose.visibility < 0.5:
            raise ValueError(
                "Head not visible"
            )

        if (
            left_foot.visibility < 0.5
            or right_foot.visibility < 0.5
        ):
            raise ValueError(
                "Feet not visible"
            )

        return True