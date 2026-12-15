"""Build with Python 3, PyMuPDF, numpy and opencv-python-headless."""
from pathlib import Path
import re

import cv2
import fitz
import numpy as np

PHONE = "561-123-4567"
HERE = Path(__file__).resolve().parent


def scene():
    with fitz.open(HERE / "Thank_You_Card_GotPrint_Print.pdf") as source:
        ref, _, w, h, bits, space = source[0].get_images()[0][:6]
        assert (w, h, bits, space) == (2135, 1435, 8, "DeviceCMYK")
        art = np.frombuffer(source.xref_stream(ref), np.uint8).reshape(h, w, 4)

    # Coordinates on the 145 dpi reference proof. Restrict retouching to type.
    def box(x, y, right, bottom):
        a, b, c, d = [round(v * 350 / 145) for v in (x, y, right, bottom)]
        return np.s_[b:d, a:c]

    c, m, y, k = cv2.split(art)
    ink = ((k > 15) | (m > 74) | (y > 102) | (c > 63)).astype('uint8') * 255
    logo = box(380, 410, 626, 501)
    mask = np.zeros_like(ink)
    for area in (box(280, 36, 710, 137), box(316, 130, 674, 164),
                 box(295, 170, 695, 216), box(300, 222, 683, 295),
                 box(312, 298, 672, 369), logo, box(385, 504, 631, 520)):
        mask[area] = ink[area]
    mask = cv2.dilate(mask, np.ones((7, 7), np.uint8))
    # Interpolate only the masked lettering on each original ink plate.
    clean = cv2.merge([cv2.inpaint(ch, mask, 6, cv2.INPAINT_NS)
                       for ch in (c, m, y, k)])
    # Reuse the thank-you wordmark and ornament above the new copy.
    dest = box(293, 116, 690, 263)
    height, width = clean[dest].shape[:2]
    alpha = cv2.GaussianBlur(cv2.dilate(ink[logo], np.ones((3, 3), np.uint8)),
                             (5, 5), 1)
    alpha = cv2.resize(alpha, (width, height))[:, :, None] / 255
    mark = cv2.resize(art[logo], (width, height), interpolation=cv2.INTER_CUBIC)
    clean[dest] = mark * alpha + clean[dest] * (1 - alpha)
    return cv2.resize(clean[-1245:], (1260, 735), interpolation=cv2.INTER_AREA)


def build():
    if not re.fullmatch(r"[0-9]{3}-[0-9]{3}-[0-9]{4}", PHONE):
        raise ValueError("Use the format 561-123-4567")
    doc = fitz.open(HERE / "Business_Card_Artwork.pdf")
    page = doc[0]
    ref, _, width, height, bits, space = page.get_images()[0][:6]
    assert (width, height, bits, space) == (1260, 735, 8, "DeviceCMYK")
    doc.update_stream(ref, scene().tobytes())

    def line(text, baseline, size, face="tibo", center=490):
        font = fitz.Font(face)
        page.insert_font(fontname=face, fontbuffer=font.buffer)
        left = center * 259.2 / 884.5 - font.text_length(text, fontsize=size) / 2
        page.insert_text((left, (baseline - 78.7) * 72 / 247),
                         text, fontname=face, fontsize=size, color=(0, 0, 0, 1))

    line("Discover Hidden Treasures", 292, 9.4, "tibi")
    line("Antiques  ·  Collectibles", 335, 8.3)
    line("Vintage Items  ·  Unique Finds", 368, 7.6)
    line("Occasionally newer finds", 399, 6.6, "tiit", 514)
    line("and everything in between.", 424, 6.6, "tiit", 514)
    line("ebay.com/usr/yamisattictreasures", 473, 6.0, center=512)
    line(PHONE, 510, 10.5, center=512)
    doc.set_metadata({"title": "Yami’s Attic Treasures Business Card"})
    doc.subset_fonts()
    doc.save(HERE / "Business_Card_GotPrint_Print.pdf", garbage=4, deflate=True)


if __name__ == "__main__":
    build()
