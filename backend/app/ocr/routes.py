from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from app.core.dependencies import get_current_user_id
from app.ocr.service import process_ocr

router = APIRouter(
    prefix="/ocr",
    tags=["OCR"]
)


@router.post("/convert")
async def convert_to_text(
    file: UploadFile = File(...),
    user_id: int = Depends(get_current_user_id)
):
    try:
        return process_ocr(file)

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    except Exception as e:
        print("ERROR:", e)
        raise HTTPException(status_code=500, detail="Internal Server Error")
