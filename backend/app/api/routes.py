from fastapi import (
    APIRouter,
    UploadFile,
    File,
    HTTPException
)

from services.measurement_service import (
    MeasurementService
)

router = APIRouter()

service = MeasurementService()


@router.get("/api/health")
def health():
    return {
        "status": "ok"
    }


@router.post("/api/measure")
async def measure(
    image: UploadFile = File(...)
):

    try:

        if image.content_type not in [
            "image/jpeg",
            "image/png"
        ]:
            raise HTTPException(
                status_code=415,
                detail="Unsupported image format"
            )

        image_bytes = await image.read()

        result = service.measure(
            image_bytes
        )

        return {
            "success": True,
            **result
        }

    except ValueError as e:

        raise HTTPException(
            status_code=422,
            detail=str(e)
        )