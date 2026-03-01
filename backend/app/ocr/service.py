import os
import uuid
import cv2
import pytesseract
import numpy as np
from pdf2image import convert_from_path

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
GENERATED_DIR = os.path.join(BASE_DIR, "generated")
os.makedirs(GENERATED_DIR, exist_ok=True)


def preprocess_image(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    gray = cv2.adaptiveThreshold(
        gray, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY, 31, 2
    )

    return gray


def process_ocr(file):
    if not file:
        raise ValueError("No file uploaded")

    filename = file.filename.lower()
    temp_path = os.path.join(GENERATED_DIR, file.filename)

    with open(temp_path, "wb") as f:
        f.write(file.file.read())

    extracted_text = ""

    # -------- IMAGE FILE --------
    if filename.endswith((".png", ".jpg", ".jpeg")):
        image = cv2.imread(temp_path)
        processed = preprocess_image(image)

        extracted_text = pytesseract.image_to_string(
            processed,
            config='--oem 3 --psm 6'
        )

    # -------- PDF FILE --------
    elif filename.endswith(".pdf"):
        pages = convert_from_path(temp_path)

        for page in pages:
            img = np.array(page)
            img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
            processed = preprocess_image(img)

            text = pytesseract.image_to_string(
                processed,
                config='--oem 3 --psm 6'
            )

            extracted_text += text + "\n"

    else:
        raise ValueError("Unsupported file type")

    if not extracted_text.strip():
        raise ValueError("No readable text found")

    output_filename = f"extracted_{uuid.uuid4().hex}.txt"
    output_path = os.path.join(GENERATED_DIR, output_filename)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(extracted_text)

    return {
        "download_url": f"/generated/{output_filename}"
    }
