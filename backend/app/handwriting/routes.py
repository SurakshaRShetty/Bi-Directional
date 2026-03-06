# # from typing import Optional
# # from fastapi import APIRouter, Form, UploadFile, File, Depends, HTTPException
# # from app.core.dependencies import get_current_user_id
# # from app.handwriting.service import process_text_to_handwriting
# # from PyPDF2 import PdfReader
# # import io

# # router = APIRouter(
# #     prefix="/handwriting",
# #     tags=["Handwriting"]
# # )


# # @router.post("/convert")
# # async def convert_text_to_handwriting(
# #     text: Optional[str] = Form(None),
# #     file: Optional[UploadFile] = File(None),
# #     font_name: str = Form("patrick"),
# #     font_size: int = Form(16),
# #     line_spacing: float = Form(25),
# #     margin: float = Form(50),
# #     jitter: float = Form(1),
# #     letter_spacing: float = Form(0),
# #     dark: bool = Form(True),
# #     ruled: bool = Form(False),
# #     user_id: int = Depends(get_current_user_id)
# # ):
# #     try:
# #         # -----------------------------
# #         # Handle File Upload
# #         # -----------------------------
# #         if file:
# #             if file.filename.endswith(".txt"):
# #                 content = await file.read()
# #                 text = content.decode("utf-8")

# #             elif file.filename.endswith(".pdf"):
# #                 content = await file.read()
# #                 pdf_reader = PdfReader(io.BytesIO(content))

# #                 extracted_text = ""
# #                 for page in pdf_reader.pages:
# #                     extracted_text += page.extract_text() or ""

# #                 text = extracted_text
# #             else:
# #                 raise ValueError("Only .txt and .pdf files supported")

# #         # -----------------------------
# #         # Validate Text
# #         # -----------------------------
# #         if not text or not text.strip():
# #             raise ValueError("No text provided")

# #         # -----------------------------
# #         # Convert to Handwriting PDF
# #         # -----------------------------
# #         return process_text_to_handwriting(
# #             text=text,
# #             font_name=font_name,
# #             font_size=font_size,
# #             line_spacing=line_spacing,
# #             margin=margin,
# #             jitter=jitter,
# #             letter_spacing=letter_spacing,
# #             dark=dark,
# #             ruled=ruled
# #         )

# #     except ValueError as e:
# #         raise HTTPException(status_code=400, detail=str(e))

# #     except Exception as e:
# #         print("ERROR:", e)
# #         raise HTTPException(status_code=500, detail="Internal Server Error")

# from fastapi import APIRouter, Form, UploadFile, File
# from .service import process_text_to_handwriting

# router = APIRouter(prefix="/handwriting", tags=["Handwriting"])


# @router.post("/convert")
# async def convert_to_handwriting(
#     text: str = Form(None),
#     file: UploadFile = File(None),
#     font_name: str = Form(...),
#     font_size: int = Form(...),
#     line_spacing: float = Form(...),
#     margin: float = Form(...),
#     jitter: float = Form(...),
#     letter_spacing: float = Form(...),
#     dark: bool = Form(...),
#     ruled: bool = Form(...)
# ):

#     # If file uploaded, read file text
#     if file:
#         contents = await file.read()
#         text = contents.decode("utf-8")

#     if not text:
#         return {"detail": "No text provided"}

#     return process_text_to_handwriting(
#         text=text,
#         font_name=font_name,
#         font_size=font_size,
#         line_spacing=line_spacing,
#         margin=margin,
#         jitter=jitter,
#         letter_spacing=letter_spacing,
#         dark=dark,
#         ruled=ruled
#     )

from fastapi import APIRouter, Form, UploadFile, File, HTTPException
from .service import process_text_to_handwriting
from PyPDF2 import PdfReader
import io

router = APIRouter(prefix="/handwriting", tags=["Handwriting"])


@router.post("/convert")
async def convert_to_handwriting(
    text: str = Form(None),
    file: UploadFile = File(None),
    font_name: str = Form(...),
    font_size: int = Form(...),
    line_spacing: float = Form(...),
    margin: float = Form(...),
    jitter: float = Form(...),
    letter_spacing: float = Form(...),
    dark: bool = Form(...),
    ruled: bool = Form(...)
):

    try:

        # -------------------------
        # If file uploaded
        # -------------------------
        if file:

            contents = await file.read()

            # TXT FILE
            if file.filename.endswith(".txt"):
                text = contents.decode("utf-8")

            # PDF FILE
            elif file.filename.endswith(".pdf"):

                pdf_reader = PdfReader(io.BytesIO(contents))

                extracted_text = ""

                for page in pdf_reader.pages:
                    extracted_text += page.extract_text() or ""

                text = extracted_text

            else:
                raise HTTPException(
                    status_code=400,
                    detail="Only .txt and .pdf files supported"
                )

        # -------------------------
        # Validate text
        # -------------------------
        if not text or not text.strip():
            raise HTTPException(
                status_code=400,
                detail="No text provided"
            )

        # -------------------------
        # Generate handwriting
        # -------------------------
        return process_text_to_handwriting(
            text=text,
            font_name=font_name,
            font_size=font_size,
            line_spacing=line_spacing,
            margin=margin,
            jitter=jitter,
            letter_spacing=letter_spacing,
            dark=dark,
            ruled=ruled
        )

    except Exception as e:
        print("HANDWRITING ERROR:", e)
        raise HTTPException(status_code=500, detail="Conversion failed")