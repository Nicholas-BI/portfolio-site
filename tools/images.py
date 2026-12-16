"""Make web-sized copies of the screenshots and the social preview card.

Run from the repository root:  python3 tools/images.py
Needs Pillow. The original PNGs in img/ stay as the full-size versions.
"""
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "img"
OUT = IMG / "web"
OUT.mkdir(exist_ok=True)

def trim_sides(im, pad=40):
    """Cut the empty page margin left and right of a screenshot."""
    bg = Image.new(im.mode, im.size, im.getpixel((2, im.height - 3)))
    box = ImageChops.difference(im, bg).convert("L").point(lambda v: 255 if v > 12 else 0).getbbox()
    if not box:
        return im
    left, right = max(0, box[0] - pad), min(im.width, box[2] + pad)
    if right - left < im.width * 0.5:
        return im
    return im.crop((left, 0, right, im.height))


def save_webp(im, path, quality=82):
    im.save(path, "WEBP", quality=quality, method=6)

for png in sorted(p for p in IMG.glob("*.png") if p.name != "social-card.png"):
    im = Image.open(png).convert("RGB")
    # Full-width copy for project pages.
    w = 1600
    full = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    save_webp(full, OUT / f"{png.stem}.webp")
    # 16:10 card thumbnail cropped from the top of the page.
    tw, th = 960, 600
    src = trim_sides(im)
    scaled = src.resize((tw, round(src.height * tw / src.width)), Image.LANCZOS)
    crop = scaled.crop((0, 0, tw, min(th, scaled.height)))
    save_webp(crop, OUT / f"{png.stem}-card.webp", quality=80)
    print("wrote", png.stem)

# Social preview card (1200 x 630), used by LinkedIn, Slack and others.
FONT_DIR = Path("/usr/share/fonts/opentype/inter")
def font(name, size):
    try:
        return ImageFont.truetype(str(FONT_DIR / name), size)
    except OSError:
        return ImageFont.load_default(size)

card = Image.new("RGB", (1200, 630), "#06281b")
d = ImageDraw.Draw(card)
# Accent bars, echoing the chart on the home page.
bars = [(60, 0.45), (90, 1), (75, 0.45), (120, 1), (140, 1)]
x = 860
for h, a in bars:
    col = "#00a862" if a == 1 else "#0b6b45"
    d.rounded_rectangle((x, 520 - h * 2, x + 46, 520), radius=6, fill=col)
    x += 62
d.rectangle((0, 0, 1200, 10), fill="#00a862")
d.text((80, 120), "Nicholas Kimber", font=font("InterDisplay-SemiBold.otf", 76), fill="#ffffff")
d.text((80, 220), "Systems Analyst · Power BI Developer", font=font("Inter-Medium.otf", 40), fill="#9fe3c3")
d.text((80, 330), "ERP and CRM data integration,", font=font("Inter-Regular.otf", 34), fill="#e9f3ee")
d.text((80, 378), "data quality and reporting people trust.", font=font("Inter-Regular.otf", 34), fill="#e9f3ee")
d.text((80, 520), "nicholas-bi.github.io/portfolio-site", font=font("Inter-Regular.otf", 26), fill="#8fb8a5")
card.save(IMG / "social-card.png", optimize=True)
print("wrote social-card.png")
