#!/usr/bin/env python3
"""Generate the 1200x630 social preview (Open Graph) image for the site.

This is the picture shown when a link to the site is shared. Edit the text in
the CONTENT block below, then run:

    python scripts/make-og-image.py

The script writes images/og-image.png, which is committed to the repo.
Requires Pillow and DejaVu Sans (set FONT_DIR if it is not found).
"""
import os
from PIL import Image, ImageDraw, ImageFont

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ---- CONTENT: edit these ----
NAME = "Yee Hsien Quek"
LINES = [
    "PhD Student", 
    "Deapartment of Civil and Environmental Engineering",
    "National University of Singapore"
]
PILLS = ["Robotics", "Assembly Sequence Planning", "Construction Automation"]
DOMAIN = "yeehsienq.github.io"
PHOTO = "yeehsien_profile_square.jpg"   # file in images/, cropped to a circle
# -----------------------------

W, H = 1200, 630
MARGIN = 70
PHOTO_SIZE = 300
BG = (255, 255, 255)          # white
BLUE = (51, 102, 204)         # #36c accent
DARK = (51, 51, 51)           # #333 text
GREY = (110, 110, 110)        # #6e6e6e subtitle
LIGHTBLUE = (235, 240, 250)   # chip backing
RULE = (230, 230, 230)        # separator and photo ring

FONT_DIRS = [
    os.environ.get("FONT_DIR"),
    "/usr/share/fonts/truetype/dejavu",
    os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts"),
    "/Library/Fonts",
]


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for d in FONT_DIRS:
        if d and os.path.exists(os.path.join(d, name)):
            return ImageFont.truetype(os.path.join(d, name), size)
    raise SystemExit("%s not found; set FONT_DIR to the folder that holds it" % name)


def fit(d, text, size, max_width, bold=False):
    """Largest font up to `size` at which `text` fits in `max_width`."""
    while size > 12:
        f = font(size, bold)
        if d.textlength(text, font=f) <= max_width:
            return f
        size -= 1
    return font(size, bold)


def circle_photo(path, size):
    """Square-crop the photo and mask it to a circle, antialiased."""
    scale = 4
    im = Image.open(path).convert("RGB")
    side = min(im.size)
    left = (im.width - side) // 2
    top = (im.height - side) // 2
    im = im.crop((left, top, left + side, top + side)).resize((size, size), Image.Resampling.LANCZOS)
    mask = Image.new("L", (size * scale, size * scale), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, size * scale - 1, size * scale - 1], fill=255)
    return im, mask.resize((size, size), Image.Resampling.LANCZOS)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Photo (top right), with a thin ring so a white backdrop still reads as a circle
    px, py = W - MARGIN - PHOTO_SIZE, 44
    photo_path = os.path.join(REPO_ROOT, "images", PHOTO)
    text_right = W - MARGIN
    if os.path.exists(photo_path):
        photo, mask = circle_photo(photo_path, PHOTO_SIZE)
        img.paste(photo, (px, py), mask)
        d.ellipse([px - 3, py - 3, px + PHOTO_SIZE + 2, py + PHOTO_SIZE + 2], outline=RULE, width=4)
        text_right = px - 40
    text_width = text_right - MARGIN

    # Name + role lines (left), shrunk if needed to stay clear of the photo
    d.text((MARGIN, 52), NAME, font=fit(d, NAME, 72, text_width, bold=True), fill=DARK)
    y = 176
    for line in LINES:
        d.text((MARGIN, y), line, font=fit(d, line, 34, text_width), fill=GREY)
        y += 56

    # separator
    d.line([MARGIN, 384, W - MARGIN, 384], fill=RULE, width=2)

    # research-area pills
    f_pill = font(28, bold=True)
    x, y = MARGIN, 422
    for p_ in PILLS:
        fw = d.textlength(p_, font=f_pill) + 44
        if x + fw > W - MARGIN:
            x = MARGIN
            y += 74
        d.rounded_rectangle([x, y, x + fw, y + 58], radius=29, fill=LIGHTBLUE)
        d.text((x + 22, y + 12), p_, font=f_pill, fill=BLUE)
        x += fw + 18

    # footer domain chip, sized to the text
    f_domain = font(30, bold=True)
    dw = d.textlength(DOMAIN, font=f_domain)
    d.rounded_rectangle([MARGIN, H - 92, MARGIN + dw + 68, H - 44], radius=24, fill=DARK)
    d.text((MARGIN + 34, H - 84), DOMAIN, font=f_domain, fill=(255, 255, 255))

    out = os.path.join(REPO_ROOT, "images", "og-image.png")
    img.save(out, "PNG")
    print("wrote", os.path.normpath(out), img.size)


if __name__ == "__main__":
    main()
