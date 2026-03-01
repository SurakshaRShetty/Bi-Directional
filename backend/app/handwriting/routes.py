from typing import Optional
from fastapi import APIRouter, Form, UploadFile, File, Depends, HTTPException
from app.core.dependencies import get_current_user_id
from app.handwriting.service import (
    process_text_to_handwriting,
    process_text_to_pdf
)
from PyPDF2 import PdfReader
import io

router = APIRouter(
    prefix="/handwriting",
    tags=["Handwriting"]
)


@router.post("/convert")
async def convert_text_to_handwriting(
    text: Optional[str] = Form(None),
    file: Optional[UploadFile] = File(None),
    mode: str = Form("text"),   # ← IMPORTANT ADDITION
    font_name: str = Form("patrick"),
    font_size: int = Form(16),
    line_spacing: float = Form(25),
    margin: float = Form(50),
    jitter: float = Form(1),
    letter_spacing: float = Form(0),
    dark: bool = Form(True),
    ruled: bool = Form(False),
    user_id: int = Depends(get_current_user_id)
):
    try:

        # -----------------------------
        # File Handling
        # -----------------------------
        if file:
            if file.filename.endswith(".txt"):
                content = await file.read()
                text = content.decode("utf-8")

            elif file.filename.endswith(".pdf"):
                content = await file.read()
                pdf_reader = PdfReader(io.BytesIO(content))

                extracted_text = ""
                for page in pdf_reader.pages:
                    extracted_text += page.extract_text() or ""

                text = extracted_text
            else:
                raise ValueError("Only .txt and .pdf files supported")

        if not text or not text.strip():
            raise ValueError("No text provided")

        # -----------------------------
        # MODE LOGIC
        # -----------------------------
        if mode == "text":
            return process_text_to_pdf(
                text=text,
                font_size=font_size,
                line_spacing=line_spacing,
                margin=margin,
                dark=dark,
                ruled=ruled
            )

        elif mode == "handwriting":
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

        else:
            raise ValueError("Invalid mode")

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    except Exception as e:
        print("ERROR:", e)
        raise HTTPException(status_code=500, detail="Internal Server Error")