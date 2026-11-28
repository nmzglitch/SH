from pydantic import BaseModel


class MeasurementResponse(
    BaseModel
):
    success: bool
    height_cm: float
    height_pixels: int
    calibration_method: str