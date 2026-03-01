import os
import uuid
import random
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.lib import colors
import textwrap


BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
GENERATED_DIR = os.path.join(BASE_DIR, "generated")
FONTS_DIR = os.path.join(BASE_DIR, "fonts")

os.makedirs(GENERATED_DIR, exist_ok=True)


# -----------------------------
# NORMAL TEXT PDF
# -----------------------------
def process_text_to_pdf(
    text: str,
    font_size: int,
    line_spacing: float,
    margin: float,
    dark: bool,
    ruled: bool
):
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
    GENERATED_DIR = os.path.join(BASE_DIR, "generated")
    os.makedirs(GENERATED_DIR, exist_ok=True)

    output_filename = f"text_{uuid.uuid4().hex}.pdf"
    output_path = os.path.join(GENERATED_DIR, output_filename)

    c = canvas.Canvas(output_path, pagesize=A4)
    width, height = A4

    c.setFont("Helvetica", font_size)
    c.setFillColor(colors.black if dark else colors.darkgray)

    # Max characters per line based on width
    max_chars = int((width - 2 * margin) / (font_size * 0.55))

    wrapped_lines = []

    for paragraph in text.split("\n"):
        wrapped_lines.extend(textwrap.wrap(paragraph, width=max_chars))
        wrapped_lines.append("")

    y_position = height - margin

    for line in wrapped_lines:
        if y_position < margin:
            c.showPage()
            c.setFont("Helvetica", font_size)
            y_position = height - margin

        if ruled:
            c.setStrokeColor(colors.lightblue)
            c.line(margin, y_position - 3, width - margin, y_position - 3)

        c.drawString(margin, y_position, line)
        y_position -= line_spacing

    c.save()

    return {
        "download_url": f"/generated/{output_filename}"
    }


# -----------------------------
# HANDWRITING PDF
# -----------------------------
# -----------------------------
# HANDWRITING PDF
# -----------------------------
def process_text_to_handwriting(
    text: str,
    font_name: str,
    font_size: int,
    line_spacing: float,
    margin: float,
    jitter: float,
    letter_spacing: float,
    dark: bool,
    ruled: bool
):

    built_in_fonts = {
        "patrick": "PatrickHand-Regular.ttf",
        "caveat": "Caveat-Regular.ttf",
        "indie": "IndieFlower-Regular.ttf"
    }

    if font_name.lower() not in built_in_fonts:
        raise ValueError("Font not found")

    font_path = os.path.join(FONTS_DIR, built_in_fonts[font_name.lower()])
    pdfmetrics.registerFont(TTFont(font_name, font_path))

    output_filename = f"handwriting_{uuid.uuid4().hex}.pdf"
    output_path = os.path.join(GENERATED_DIR, output_filename)

    c = canvas.Canvas(output_path, pagesize=A4)
    width, height = A4

    # 🔥 WRAPPING LOGIC
    max_chars = int((width - 2 * margin) / (font_size * 0.55))

    wrapped_lines = []

    for paragraph in text.split("\n"):
        wrapped_lines.extend(textwrap.wrap(paragraph, width=max_chars))
        wrapped_lines.append("")

    y_position = height - margin
    x_start = margin

    for line in wrapped_lines:

        if y_position < margin:
            c.showPage()
            y_position = height - margin

        if ruled:
            draw_ruled_lines(c, margin, line_spacing)

        c.setFont(font_name, font_size)
        c.setFillColor(colors.black if dark else colors.darkgray)

        x_position = x_start + random.uniform(-jitter, jitter)

        for char in line:
            c.drawString(x_position, y_position, char)
            x_position += font_size * 0.55 + letter_spacing

        y_position -= line_spacing

    c.save()

    return {
        "download_url": f"/generated/{output_filename}"
    }


# -----------------------------
# RULED LINES
# -----------------------------
def draw_ruled_lines(c, margin, line_spacing):
    width, height = A4
    y = height - margin
    c.setStrokeColor(colors.lightblue)

    while y > margin:
        c.line(margin, y, width - margin, y)
        y -= line_spacing