# import os
# import uuid
# import io
# from PIL import Image
# import pytesseract
# from pdf2image import convert_from_bytes
# from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
# from reportlab.lib.styles import getSampleStyleSheet
# from reportlab.lib.units import inch

# # 🔴 Set Tesseract Path (keep as it is)
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# # 🔴 Your REAL Poppler Path
# POPPLER_PATH = r"C:\Users\ADMIN\Downloads\Release-25.12.0-0\poppler-25.12.0\Library\bin"

# BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
# GENERATED_DIR = os.path.join(BASE_DIR, "generated")

# os.makedirs(GENERATED_DIR, exist_ok=True)


# # =====================================
# # OCR PROCESS (IMAGE / PDF / TXT)
# # =====================================
# async def process_ocr(file):

#     contents = await file.read()
#     filename = file.filename.lower()
#     extracted_text = ""

#     # IMAGE FILES
#     if filename.endswith((".png", ".jpg", ".jpeg")):
#         image = Image.open(io.BytesIO(contents))
#         image = image.convert("L")
#         image.thumbnail((1200, 1200))
#         extracted_text = pytesseract.image_to_string(image)

#     # PDF FILES
#     elif filename.endswith(".pdf"):
#         images = convert_from_bytes(
#             contents,
#             poppler_path=POPPLER_PATH
#         )

#         for img in images:
#             img = img.convert("L")
#             extracted_text += pytesseract.image_to_string(img) + "\n"

#     # TXT FILES
#     elif filename.endswith(".txt"):
#         extracted_text = contents.decode("utf-8")

#     else:
#         raise ValueError("Unsupported file type")

#     return {
#         "extracted_text": extracted_text
#     }


# # =====================================
# # GENERATE PDF FROM EDITED TEXT
# # =====================================
# def generate_pdf_from_text(text: str):

#     filename = f"edited_{uuid.uuid4().hex}.pdf"
#     filepath = os.path.join(GENERATED_DIR, filename)

#     doc = SimpleDocTemplate(filepath)
#     elements = []
#     styles = getSampleStyleSheet()
#     style = styles["Normal"]

#     for line in text.split("\n"):
#         elements.append(Paragraph(line, style))
#         elements.append(Spacer(1, 0.2 * inch))

#     doc.build(elements)

#     return {
#         "download_url": f"/generated/{filename}"
#     }
from email.mime import image
import os
import uuid
import io
from PIL import Image
import pytesseract
from pdf2image import convert_from_bytes
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors

# -----------------------------
# Tesseract Path
# -----------------------------
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# -----------------------------
# Poppler Path
# -----------------------------
POPPLER_PATH = r"C:\Users\ADMIN\Downloads\Release-25.12.0-0\poppler-25.12.0\Library\bin"

# -----------------------------
# Paths
# -----------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
GENERATED_DIR = os.path.join(BASE_DIR, "generated")

os.makedirs(GENERATED_DIR, exist_ok=True)


# =====================================
# OCR PROCESS (IMAGE / PDF / TXT)
# =====================================
async def process_ocr(file):

    contents = await file.read()
    filename = file.filename.lower()

    extracted_text = ""

    # IMAGE
    if filename.endswith((".png", ".jpg", ".jpeg")):
        image = Image.open(io.BytesIO(contents))
        image = image.convert("L")
        if image.width > 1500:
            image = image.resize((1500, int(image.height * (1500 / image.width))))
        custom_config = r'--oem 3 --psm 6'

        extracted_text = pytesseract.image_to_string(
        image,
        config=custom_config
)

        # image = Image.open(io.BytesIO(contents))
        # image = image.convert("L")
        # image.thumbnail((1200, 1200))

        # extracted_text = pytesseract.image_to_string(image)

    # PDF
    elif filename.endswith(".pdf"):

        images = convert_from_bytes(
            contents,
            poppler_path=POPPLER_PATH
        )

        for img in images:
            img = img.convert("L")
            extracted_text += pytesseract.image_to_string(img) + "\n"

    # TXT
    elif filename.endswith(".txt"):

        extracted_text = contents.decode("utf-8")

    else:
        raise ValueError("Unsupported file type")

    return {
        "extracted_text": extracted_text
    }


# =====================================
# DRAW RULED PAGE
# =====================================
def draw_ruled_lines(c, margin, line_spacing):

    width, height = A4
    y = height - margin

    c.setStrokeColor(colors.lightblue)

    while y > margin:

        c.line(margin, y, width - margin, y)
        y -= line_spacing


# =====================================
# GENERATE PDF FROM TEXT
# =====================================
def generate_pdf_from_text(
    text: str,
    font_size: int,
    line_spacing: float,
    margin: float,
    dark: bool,
    ruled: bool
):

    filename = f"edited_{uuid.uuid4().hex}.pdf"
    filepath = os.path.join(GENERATED_DIR, filename)

    c = canvas.Canvas(filepath, pagesize=A4)

    width, height = A4

    c.setFont("Helvetica", font_size)
    c.setFillColor(colors.black if dark else colors.darkgray)

    # Draw ruled page
    if ruled:
        draw_ruled_lines(c, margin, line_spacing)

    y_position = height - margin

    for paragraph in text.split("\n"):

        # New page
        if y_position < margin:

            c.showPage()

            if ruled:
                draw_ruled_lines(c, margin, line_spacing)

            c.setFont("Helvetica", font_size)
            c.setFillColor(colors.black if dark else colors.darkgray)

            y_position = height - margin

        c.drawString(margin, y_position, paragraph)

        y_position -= line_spacing

    c.save()

    return {
        "download_url": f"/generated/{filename}"
    }