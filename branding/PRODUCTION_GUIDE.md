# Yami’s Attic Treasures production files

## GotPrint: square corners, full-color front on gloss stock
- `Business_Card_GotPrint_Print.pdf`: 3.50 × 2.00 in trim; 3.60 × 2.10 in page. CMYK GRACoL at 350 ppi.
- `Thank_You_Card_GotPrint_Print.pdf`: 6.00 × 4.00 in trim; 6.10 × 4.10 in page. CMYK GRACoL at 350 ppi. Original JPG art remains unchanged.
- Each bleed is 0.05 inch per edge, with artwork to the page edge and no printed crop marks. Select the square-corner product template and review a proof on gloss before a full run. The gold is process CMYK, not foil.
- [GotPrint print-file instructions](https://www.gotprint.com/resources/preparing-files.html)

## Storefront banners
- `Yamis_Attic_Whitewash_Scroll_Banner_Refined.png` is the eBay billboard file, 1280 × 290 px.
- `YAT_Etsy_Big_Banner_1600x400.jpg` and `YAT_Etsy_Mini_Banner_1600x213.jpg` meet Etsy’s recommended sizes. I recommend the Big version for this artwork. Mini fits the whole scene with side margins.
- `YAT_Banner_Master_3200x725.png` is the largest standard-ratio export. `YAT_Etsy_Big_Master_3200x800.png` is the 2× Etsy Big export. `YAT_Banner_Editable_Layout.svg` embeds the original-resolution raster artwork and correction layers; it can be resized, but it is not infinitely sharp vector art.
- [eBay billboard specifications](https://www.ebay.com/help/selling/ebay-stores/manage-ebay-store?id=4090) · [Etsy banner specifications](https://help.etsy.com/hc/en-us/articles/115015663347-Requirements-and-Best-Practices-for-Images-in-Your-Etsy-Shop)

## Changing the business card number

**561-123-4567 is a placeholder. Replace it before ordering.** Edit `PHONE` in
`branding/build_card.py`. With PyMuPDF, NumPy and opencv-python-headless installed,
run `python3 branding/build_card.py` from the repository root.
The thank-you print PDF supplies the CMYK scene and gold wordmark.
The build crops the upper wall to fit, removes the thank-you lettering,
and sets the tagline, URL and phone as embedded text. The original
`Business_Card_Artwork.pdf` supplies the printed category scroll, page
geometry and print profile.
Review both pieces on the same stock before ordering. Submit only
`Business_Card_GotPrint_Print.pdf` for business cards.

## Banner sharpness check

- The sourcing dashboard embeds the exact 3200 × 725 PNG. Keep that full file when updating the dashboard.
- Both 3200 px exports show some softness around lettering at 100% zoom. The SVG contains a 1280 × 290 raster base. For sharper large-format output, obtain higher-resolution original art or rebuild the lettering as vectors. Enlarging the SVG again will retain the same detail limit.
- The eBay and Etsy exports look clear at their intended sizes. Keep them at those sizes. Etsy Mini has the smallest lettering because of the side margins. Prefer Big for readability.
- The homepage embeds a separate 2000 × 458 WebP with different artwork. It looks clear at the current 1240 CSS pixel maximum width but falls short of 2480 pixels for full 2× display density. Use a higher-resolution original of that design for a future 2× replacement.
