# import os
# import uuid
# import random
# from reportlab.pdfgen import canvas
# from reportlab.lib.pagesizes import A4
# from reportlab.pdfbase.ttfonts import TTFont
# from reportlab.pdfbase import pdfmetrics
# from reportlab.lib import colors

# BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
# GENERATED_DIR = os.path.join(BASE_DIR, "generated")
# FONTS_DIR = os.path.join(BASE_DIR, "fonts")

# os.makedirs(GENERATED_DIR, exist_ok=True)


# def process_text_to_handwriting(
#     text: str,
#     font_name: str,
#     font_size: int,
#     line_spacing: float,
#     margin: float,
#     jitter: float,
#     letter_spacing: float,
#     dark: bool,
#     ruled: bool
# ):

#     built_in_fonts = {
#         "patrick": "PatrickHand-Regular.ttf",
#         "caveat": "Caveat-Regular.ttf",
#         "indie": "IndieFlower-Regular.ttf",
#         "shadows": "ShadowsIntoLight-Regular.ttf",
#         "dancing": "DancingScript-Regular.ttf",
#         "gloria": "GloriaHallelujah-Regular.ttf",
#         "architects": "ArchitectsDaughter-Regular.ttf",
#         "kalam": "Kalam-Regular.ttf",
#         "homemade": "HomemadeApple-Regular.ttf"
#     }

#     # Handwriting fonts
#     if font_name.lower() in built_in_fonts:
#         font_path = os.path.join(FONTS_DIR, built_in_fonts[font_name.lower()])
#         pdfmetrics.registerFont(TTFont(font_name, font_path))

#     # Normal text fonts (for text mode)
#     else:
#         font_name = "Helvetica"

#     output_filename = f"handwriting_{uuid.uuid4().hex}.pdf"
#     output_path = os.path.join(GENERATED_DIR, output_filename)

#     c = canvas.Canvas(output_path, pagesize=A4)
#     width, height = A4

#     y_position = height - margin

#     for paragraph in text.split("\n"):

#         x_position = margin

#         for char in paragraph:

#             y_offset = random.uniform(-jitter, jitter)
#             rotation = random.uniform(-1.5, 1.5)

#             c.saveState()
#             c.setFont(font_name, font_size)
#             c.setFillColor(colors.black if dark else colors.darkgray)
#             c.translate(x_position, y_position + y_offset)
#             c.rotate(rotation)
#             c.drawString(0, 0, char)
#             c.restoreState()

#             char_width = pdfmetrics.stringWidth(char, font_name, font_size)
#             x_position += char_width + letter_spacing

#             if x_position > width - margin:
#                 y_position -= line_spacing
#                 x_position = margin

#         if ruled:
#             c.setStrokeColor(colors.lightblue)
#             c.line(margin, y_position - 3, width - margin, y_position - 3)

#         y_position -= line_spacing

#         if y_position < margin:
#             c.showPage()
#             y_position = height - margin

#     c.save()

#     return {
#         "download_url": f"/generated/{output_filename}"
#     }

import os
import uuid
import random
import textwrap
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.lib import colors

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
GENERATED_DIR = os.path.join(BASE_DIR, "generated")
FONTS_DIR = os.path.join(BASE_DIR, "fonts")

os.makedirs(GENERATED_DIR, exist_ok=True)


# --------------------------------
# Draw ruled notebook page
# --------------------------------
def draw_ruled_page(c, margin, line_spacing):

    width, height = A4
    y = height - margin

    c.setStrokeColor(colors.lightblue)

    while y > margin:
        c.line(margin, y, width - margin, y)
        y -= line_spacing


# --------------------------------
# MAIN CONVERSION FUNCTION
# --------------------------------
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
        "indie": "IndieFlower-Regular.ttf",
        "shadows": "ShadowsIntoLight-Regular.ttf",
        "dancing": "DancingScript-Regular.ttf",
        "gloria": "GloriaHallelujah-Regular.ttf",
        "architects": "ArchitectsDaughter-Regular.ttf",
        "kalam": "Kalam-Regular.ttf",
        "homemade": "HomemadeApple-Regular.ttf"
    }

    # -------------------------------
    # FONT SELECTION
    # -------------------------------
    if font_name.lower() in built_in_fonts:

        font_path = os.path.join(FONTS_DIR, built_in_fonts[font_name.lower()])
        pdfmetrics.registerFont(TTFont(font_name, font_path))

    else:
        # TEXT MODE
        font_name = "Helvetica"

    # -------------------------------
    # CREATE PDF
    # -------------------------------
    output_filename = f"handwriting_{uuid.uuid4().hex}.pdf"
    output_path = os.path.join(GENERATED_DIR, output_filename)

    c = canvas.Canvas(output_path, pagesize=A4)
    width, height = A4

    # Draw ruled page FIRST
    if ruled:
        draw_ruled_page(c, margin, line_spacing)

    # -------------------------------
    # TEXT WRAPPING
    # -------------------------------
    max_chars = int((width - 2 * margin) / (font_size * 0.55))

    wrapped_lines = []

    for paragraph in text.split("\n"):
        wrapped_lines.extend(textwrap.wrap(paragraph, width=max_chars))
        wrapped_lines.append("")

    y_position = height - margin

    # -------------------------------
    # WRITE TEXT
    # -------------------------------
    for line in wrapped_lines:

        if y_position < margin:
            c.showPage()

            if ruled:
                draw_ruled_page(c, margin, line_spacing)

            y_position = height - margin

        x_position = margin

        for char in line:

            y_offset = random.uniform(-jitter, jitter)
            rotation = random.uniform(-1.2, 1.2)

            c.saveState()

            c.setFont(font_name, font_size)
            c.setFillColor(colors.black if dark else colors.darkgray)

            c.translate(x_position, y_position + y_offset)
            c.rotate(rotation)

            c.drawString(0, 0, char)

            c.restoreState()

            char_width = pdfmetrics.stringWidth(char, font_name, font_size)

            x_position += char_width + letter_spacing

        y_position -= line_spacing

    c.save()

    return {
        "download_url": f"/generated/{output_filename}"
    }