
# from fastapi import APIRouter, UploadFile, File, HTTPException, Body
# from app.ocr.service import process_ocr, generate_pdf_from_text

# router = APIRouter(
#     prefix="/ocr",
#     tags=["OCR"]
# )

# # Extract text
# @router.post("/convert")
# async def convert_to_text(file: UploadFile = File(...)):
#     try:
#         return await process_ocr(file)
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))


# # Download edited PDF
# @router.post("/download-pdf")
# async def download_pdf(text: str = Body(...)):
#     try:
#         return generate_pdf_from_text(text)
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))

from fastapi import APIRouter, UploadFile, File, HTTPException, Body
from app.ocr.service import process_ocr, generate_pdf_from_text

router = APIRouter(
    prefix="/ocr",
    tags=["OCR"]
)


# =====================================
# OCR CONVERT
# =====================================
@router.post("/convert")
async def convert_to_text(file: UploadFile = File(...)):
    try:
        return await process_ocr(file)
    except Exception as e:
        print("OCR ERROR:", e)
        raise HTTPException(status_code=500, detail=str(e))


# =====================================
# DOWNLOAD EDITED PDF
# =====================================
@router.post("/download-pdf")
async def download_pdf(data: dict = Body(...)):

    try:

        text = data.get("text", "")
        font_size = int(data.get("font_size", 16))
        line_spacing = float(data.get("line_spacing", 25))
        margin = float(data.get("margin", 50))
        dark = bool(data.get("dark", True))
        ruled = bool(data.get("ruled", False))

        return generate_pdf_from_text(
            text=text,
            font_size=font_size,
            line_spacing=line_spacing,
            margin=margin,
            dark=dark,
            ruled=ruled
        )

    except Exception as e:
        print("PDF ERROR:", e)
        raise HTTPException(status_code=500, detail=str(e))