"""Regenerate the GotPrint card with Python 3, Pillow and PyMuPDF."""
from pathlib import Path
import re

import fitz
from PIL import Image

PHONE = "561-123-4567"
HERE = Path(__file__).resolve().parent


def build():
    if not re.fullmatch(r"[0-9]{3}-[0-9]{3}-[0-9]{4}", PHONE):
        raise ValueError("Use the format 561-123-4567")
    doc = fitz.open(HERE / "Business_Card_Artwork.pdf")
    page = doc[0]
    image, = page.get_images()
    ref, _, width, height, bits, space = image[:6]
    assert (width, height, bits, space) == (1260, 735, 8, "DeviceCMYK")
    art = Image.frombytes("CMYK", (width, height), doc.xref_stream(ref))
    # Reserve the last 49 rows for extra floor below the contact details.
    scene = art.resize((1260, 686), Image.Resampling.LANCZOS)
    art.paste(scene, (0, 0))
    floor = scene.crop((0, 645, 1260, 686))
    art.paste(floor.resize((1260, 90), Image.Resampling.LANCZOS), (0, 645))
    doc.update_stream(ref, art.tobytes())
    # Embed the serif digits as selectable text, with a single black plate.
    font = fitz.Font("tibo")
    page.insert_font(fontname="Contact", fontbuffer=font.buffer)
    size = 10.5
    left = (page.rect.width - font.text_length(PHONE, fontsize=size)) / 2
    page.insert_text((left, 139), PHONE, fontname="Contact", fontsize=size,
                     color=(0, 0, 0, 1))
    doc.set_metadata({"title": "Yami’s Attic Treasures Business Card"})
    doc.subset_fonts()
    doc.save(HERE / "Business_Card_GotPrint_Print.pdf", garbage=4, deflate=True)


if __name__ == "__main__":
    build()
