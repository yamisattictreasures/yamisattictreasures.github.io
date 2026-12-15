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


def add_scroll(background, original):
    # Trace the original printed parchment and brass rollers at 350 ppi.
    scroll = original[262:522, 573:963]
    outline = np.array([
        (25, 28), (31, 27), (32, 22), (36, 22), (38, 26), (45, 26),
        (49, 12), (55, 12), (61, 24), (66, 19), (320, 18), (326, 23),
        (333, 11), (340, 11), (345, 26), (353, 26), (355, 22), (359, 22),
        (360, 28), (365, 28), (365, 33), (360, 33), (358, 39), (354, 39),
        (353, 34), (345, 34), (340, 47), (334, 47), (325, 40), (328, 58),
        (326, 90), (329, 156), (330, 210), (326, 226), (333, 225),
        (339, 218), (345, 218), (351, 233), (358, 233), (360, 228),
        (365, 228), (368, 237), (378, 238), (378, 244), (368, 244),
        (365, 251), (360, 251), (357, 242), (350, 242), (346, 255),
        (339, 255), (331, 247), (65, 249), (60, 244), (52, 255),
        (45, 255), (40, 242), (34, 241), (32, 246), (28, 246),
        (26, 241), (22, 241), (22, 235), (27, 235), (29, 229),
        (33, 229), (35, 233), (41, 233), (47, 218), (53, 218),
        (60, 226), (63, 222), (59, 198), (63, 145), (60, 133),
        (64, 100), (62, 54), (67, 40), (60, 41), (54, 49), (48, 49),
        (44, 34), (37, 34), (35, 39), (31, 39), (30, 34), (25, 34)])
    mask = cv2.fillPoly(np.zeros(scroll.shape[:2], np.float32), [outline], 1)
    # Fit between the existing tagline and URL without moving either line.
    scroll = cv2.resize(scroll, (390, 225), interpolation=cv2.INTER_AREA)
    mask = cv2.resize(mask, (390, 225), interpolation=cv2.INTER_AREA)
    alpha = cv2.GaussianBlur(mask, (5, 5), 0.8)[:, :, None]
    # Keep the shadow on the black plate and leave the wall outside it intact.
    region = background[307:532, 518:908]
    shadow = cv2.GaussianBlur(mask, (39, 39), 8)
    region[7:, 5:, 3] = np.minimum(255, region[7:, 5:, 3] + 64 * shadow[:-7, :-5])
    region[:] = np.rint(scroll * alpha + region * (1 - alpha))


def build():
    if not re.fullmatch(r"[0-9]{3}-[0-9]{3}-[0-9]{4}", PHONE):
        raise ValueError("Use the format 561-123-4567")
    doc = fitz.open(HERE / "Business_Card_Artwork.pdf")
    page = doc[0]
    ref, _, width, height, bits, space = page.get_images()[0][:6]
    assert (width, height, bits, space) == (1260, 735, 8, "DeviceCMYK")
    background = scene()
    original = np.frombuffer(doc.xref_stream(ref), np.uint8).reshape(height, width, 4)
    add_scroll(background, original)
    doc.update_stream(ref, background.tobytes())

    def line(text, baseline, size, face="tibo", center=490):
        font = fitz.Font(face)
        page.insert_font(fontname=face, fontbuffer=font.buffer)
        left = center * 259.2 / 884.5 - font.text_length(text, fontsize=size) / 2
        page.insert_text((left, (baseline - 78.7) * 72 / 247),
                         text, fontname=face, fontsize=size, color=(0, 0, 0, 1))

    line("Discover Hidden Treasures", 292, 9.4, "tibi")
    line("ebay.com/usr/yamisattictreasures", 473, 6.0, center=512)
    line(PHONE, 510, 10.5, center=512)
    doc.set_metadata({"title": "Yami’s Attic Treasures Business Card"})
    doc.subset_fonts()
    doc.save(HERE / "Business_Card_GotPrint_Print.pdf", garbage=4, deflate=True)


if __name__ == "__main__":
    build()
