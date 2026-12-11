"""
SYNTHWORKS: raster icons and the social share card.

    python tools/make_icons.py

Writes assets/icons/*.png (favicon, Apple touch icon, PWA icons, the
512px logo Google uses for the brand) and assets/og-image.png (the
1200x630 card shown when a link is shared). Needs Pillow; run it only
when the mark or the tagline changes. Also writes
assets/work/thumbs/*.webp, the small site previews in the About band;
run it again after adding a site to WORK. The pages themselves never need it.
"""
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
NAVY, MIST, ICE, SIGNAL, INK = (11, 26, 51), (238, 243, 252), (138, 180, 255), (36, 87, 214), (29, 29, 31)
# the mark: two half-discs of radius 95, centres on an axis 4.75 degrees from vertical (see brand/guidelines.html)
VIEW = (205, 142, 203, 283)  # x, y, w, h of the mark's viewBox
HALVES = [((302.86, 239.675), -1), ((310.14, 327.325), +1)]  # centre, sweep (-1: left half, +1: right half)
R = 95.0
A0 = math.atan2(-94.675, -7.86)  # the axis, pointing up


def mark_polys(x, y, h):
    """Polygons for the mark drawn h pixels tall with its viewBox's top-left at (x, y)."""
    k = h / VIEW[3]
    polys = []
    for (cx, cy), sweep in HALVES:
        pts = [(cx + R * math.cos(A0 + sweep * math.pi * i / 180), cy + R * math.sin(A0 + sweep * math.pi * i / 180)) for i in range(181)]
        polys.append([(x + (px - VIEW[0]) * k, y + (py - VIEW[1]) * k) for px, py in pts])
    return polys, VIEW[2] * k


def draw_mark(img, cx, cy, h, fill):
    ss = 4  # draw large and scale down for smooth edges
    big = Image.new('L', (img.width * ss, img.height * ss), 0)
    d = ImageDraw.Draw(big)
    w = VIEW[2] / VIEW[3] * h
    polys, _ = mark_polys((cx - w / 2) * ss, (cy - h / 2) * ss, h * ss)
    for p in polys:
        d.polygon(p, fill=255)
    mask = big.resize(img.size, Image.LANCZOS)
    img.paste(Image.new('RGBA', img.size, fill + (255,)), (0, 0), mask)


def rounded_tile(size, radius, bg):
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    ss = 4
    m = Image.new('L', (size * ss, size * ss), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, size * ss - 1, size * ss - 1), radius * ss, fill=255)
    img.paste(Image.new('RGBA', (size, size), bg + (255,)), (0, 0), m.resize((size, size), Image.LANCZOS))
    return img


def icon(size, rounded=True, scale=0.72, bg=INK):
    img = rounded_tile(size, round(size * 15 / 64), bg) if rounded else Image.new('RGBA', (size, size), bg + (255,))
    draw_mark(img, size / 2, size / 2, size * scale, (255, 255, 255))
    return img


def font(names, size):
    for n in names:
        for base in (Path('C:/Windows/Fonts'), Path('/usr/share/fonts/truetype'), Path('/Library/Fonts')):
            f = base / n
            if f.exists():
                return ImageFont.truetype(str(f), size)
    return ImageFont.load_default()


def og_card():
    W, H = 1200, 630
    img = Image.new('RGBA', (W, H), NAVY + (255,))
    # light pooling in two corners, like the site's ground
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    g = ImageDraw.Draw(glow)
    g.ellipse((640, -360, 1500, 420), fill=SIGNAL + (150,))
    g.ellipse((-300, 380, 520, 980), fill=ICE + (60,))
    img = Image.alpha_composite(img, glow.filter(ImageFilter.GaussianBlur(120)))
    d = ImageDraw.Draw(img)
    # the measured mark on the right, with a faint construction circle behind it
    for (cx, cy), _ in HALVES:
        k = 380 / VIEW[3]
        ox, oy = 905 - VIEW[2] * k / 2, H / 2 - 190
        x, y = ox + (cx - VIEW[0]) * k, oy + (cy - VIEW[1]) * k
        d.ellipse((x - R * k, y - R * k, x + R * k, y + R * k), outline=ICE + (90,), width=2)
    draw_mark(img, 905, H / 2, 380, (255, 255, 255))
    d = ImageDraw.Draw(img)
    bold = ['seguisb.ttf', 'segoeuib.ttf', 'DejaVuSans-Bold.ttf', 'Arial Bold.ttf']
    reg = ['segoeui.ttf', 'DejaVuSans.ttf', 'Arial.ttf']
    d.text((84, 92), 'SYNTHWORKS', font=font(bold, 34), fill=ICE)
    y = 168
    for line in ('Build a stronger', 'digital presence.', 'Win more business.'):
        d.text((80, y), line, font=font(bold, 70), fill=MIST)
        y += 84
    d.text((84, 440), 'Websites, SEO, branding and AI automation', font=font(reg, 30), fill=(196, 210, 236))
    d.text((84, 480), 'Surat, India  ·  Free consultation', font=font(reg, 30), fill=(196, 210, 236))
    d.rounded_rectangle((84, 540, 84 + 330, 540 + 4), 2, fill=ICE)
    return img.convert('RGB')


def main():
    out = ROOT / 'assets' / 'icons'
    out.mkdir(parents=True, exist_ok=True)
    icon(32, scale=0.74).save(out / 'favicon-32.png')
    icon(180, rounded=False, scale=0.62).save(out / 'apple-touch-icon.png')   # iOS rounds the corners itself
    icon(192).save(out / 'icon-192.png')
    icon(512).save(out / 'icon-512.png')
    icon(512, rounded=False, scale=0.5).save(out / 'icon-maskable-512.png')  # safe zone for Android masks
    og_card().save(ROOT / 'assets' / 'og-image.png', optimize=True)
    print('Wrote assets/icons/*.png and assets/og-image.png')


if __name__ == '__main__':
    main()


def work_thumbs():
    """240x150 previews of each live site for the About band's strip (a few KB each)."""
    out = ROOT / 'assets' / 'work' / 'thumbs'
    out.mkdir(exist_ok=True)
    for src in sorted((ROOT / 'assets' / 'work').glob('*.webp')):
        im = Image.open(src).convert('RGB')
        w, h = im.size
        im = im.crop((0, 0, w, round(w * 10 / 16))).resize((240, 150), Image.LANCZOS)
        im.save(out / src.name, 'WEBP', quality=78, method=6)
    print('thumbs', len(list(out.glob('*.webp'))))


if __name__ == '__main__':
    work_thumbs()
