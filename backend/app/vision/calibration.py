import cv2


class Calibration:

    MARKER_SIZE_CM = 9.0

    def calculate_scale(
        self,
        image
    ):

        print("Searching ArUco marker...")

        aruco = cv2.aruco

        dictionary = aruco.getPredefinedDictionary(
            aruco.DICT_5X5_250
        )

        detector = aruco.ArucoDetector(
            dictionary
        )

        corners, ids, _ = detector.detectMarkers(
            image
        )

        print("Detected IDs:", ids)

        if ids is None:
            print("ERROR: ArUco marker not found")
            raise ValueError(
                "ArUco marker not found"
            )

        marker = corners[0][0]

        side_px = cv2.norm(
            marker[0],
            marker[1]
        )

        cm_per_pixel = (
            self.MARKER_SIZE_CM /
            side_px
        )

        print("Scale =", cm_per_pixel)

        return cm_per_pixel