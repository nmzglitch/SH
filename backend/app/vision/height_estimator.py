class HeightEstimator:

    CM_PER_PIXEL = 0.25

    def __init__(self):
        pass

    def estimate_height(
        self,
        landmarks,
        image_height
    ):

        head_y = min(
            landmarks[0].y * image_height,
            landmarks[2].y * image_height,
            landmarks[5].y * image_height,
            landmarks[7].y * image_height,
            landmarks[8].y * image_height
        )

        foot_y = max(
            landmarks[29].y * image_height,
            landmarks[30].y * image_height,
            landmarks[31].y * image_height,
            landmarks[32].y * image_height
        )

        height_pixels = abs(
            foot_y - head_y
        )

        height_cm = (
            height_pixels *
            self.CM_PER_PIXEL
        )

        return (
            round(height_cm, 1),
            int(height_pixels)
        )