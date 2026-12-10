from pathlib import Path

from fastapi import (
    APIRouter,
    File,
    Form,
    HTTPException,
    Request,
    UploadFile
)

from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.database.database import (
    get_history,
    save_measurement
)

from app.services.measurement_service import (
    MeasurementService
)

router = APIRouter()

service = MeasurementService()

TEMPLATES_DIR = (
    Path(__file__)
    .resolve()
    .parent
    .parent
    / "templates"
)

templates = Jinja2Templates(
    directory=str(TEMPLATES_DIR)
)


@router.get("/", response_class=HTMLResponse)
async def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="home.html"
    )


@router.get("/measure", response_class=HTMLResponse)
async def measure_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


@router.get("/api/health")
def health():

    return {
        "status": "ok"
    }


@router.get("/api/history")
def history():

    return get_history()


@router.post("/api/measure")
async def measure_height(
    image: UploadFile = File(...),
    known_height_cm: float = Form(...)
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

        if not image_bytes:
            raise HTTPException(
                status_code=400,
                detail="Empty file"
            )

        result = service.measure(
            image_bytes,
            known_height_cm
        )

        save_measurement(
            result["estimated_height_cm"]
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

    except Exception as e:

        import traceback

        traceback.print_exc()

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )