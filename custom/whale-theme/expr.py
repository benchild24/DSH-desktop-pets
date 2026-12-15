"""Facial expression variants of the front sprite (front.png). Coordinates are
in the 'sub' frame: front.png shifted left by DX (the original 478px crop)."""
import math
from PIL import Image, ImageDraw, ImageFilter
DX = 50
S = 4
NAVY = (40, 40, 80, 255)
MOUTH = (170, 80, 90, 255)
LE, RE, MO = (141, 242), (236, 236), (189, 280)   # left eye, right eye, mouth centers

def _base():
    full = Image.open('front.png').convert('RGBA')
    return full, full.crop((DX, 0, full.width, full.height))

def _erase(im, eyes=(True, True), mouth=False):
    skin = im.getpixel((190, 245))[:3]
    m = Image.new('L', im.size, 0); d = ImageDraw.Draw(m)
    if eyes[0]: d.ellipse((109, 210, 171, 274), fill=255)
    if eyes[1]: d.ellipse((205, 207, 262, 266), fill=255)
    if mouth: d.ellipse((168, 264, 210, 297), fill=255)
    return Image.composite(Image.new('RGBA', im.size, skin + (255,)), im, m.filter(ImageFilter.GaussianBlur(2.5)))

def _blush(im, strength=90, big=False):
    bl = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(bl)
    g = 6 if big else 0
    d.ellipse((112 - g, 268 - g // 2, 150 + g, 286 + g // 2), fill=(255, 140, 150, strength))
    d.ellipse((228 - g, 262 - g // 2, 266 + g, 280 + g // 2), fill=(255, 140, 150, strength))
    im.alpha_composite(bl.filter(ImageFilter.GaussianBlur(4)))
    if big:  # little hatch lines on cheeks
        ln = Image.new('RGBA', (im.width * S, im.height * S), (0, 0, 0, 0)); ld = ImageDraw.Draw(ln)
        for cx, cy in ((131, 277), (247, 271)):
            for k in (-8, 0, 8):
                ld.line([((cx + k - 3) * S, (cy + 4) * S), ((cx + k + 3) * S, (cy - 4) * S)], fill=(230, 90, 110, 200), width=2 * S)
        im.alpha_composite(ln.resize(im.size, Image.LANCZOS))

def _lines(im, fn):
    ln = Image.new('RGBA', (im.width * S, im.height * S), (0, 0, 0, 0))
    fn(ImageDraw.Draw(ln), lambda *v: tuple(x * S for x in v))
    im.alpha_composite(ln.resize(im.size, Image.LANCZOS))

def _finish(full, sub):
    full.paste(sub, (DX, 0)); return full

def pout():
    full, im = _base(); im = _erase(im, mouth=True)
    def f(d, P):
        # >  < eyes
        for (cx, cy), s in ((LE, 1), (RE, -1)):
            d.line([P(cx - 14 * s, cy - 12), P(cx + 10 * s, cy), P(cx - 14 * s, cy + 12)], fill=NAVY, width=5 * S, joint='curve')
        # puffy wavy mouth
        x, y = MO
        d.line([P(x - 12, y + 2), P(x - 6, y - 3), P(x, y + 2), P(x + 6, y - 3), P(x + 12, y + 2)], fill=MOUTH, width=3 * S, joint='curve')
    _lines(im, f); _blush(im, 130, big=True)
    return _finish(full, im)

def dizzy():
    full, im = _base(); im = _erase(im, mouth=True)
    def f(d, P):
        for cx, cy in (LE, RE):
            pts = []
            for k in range(60):
                a = k / 60 * 2 * math.pi * 2.6; r = 2 + 18 * k / 60
                pts.append(P(cx + r * math.cos(a), cy + r * math.sin(a)))
            d.line(pts, fill=NAVY, width=3 * S, joint='curve')
        x, y = MO
        d.line([P(x - 14, y), P(x - 7, y - 5), P(x, y), P(x + 7, y - 5), P(x + 14, y)], fill=MOUTH, width=3 * S, joint='curve')
    _lines(im, f); _blush(im, 70)
    return _finish(full, im)

def wink():
    full, im = _base(); im = _erase(im, eyes=(True, False))
    def f(d, P):
        cx, cy = LE
        d.arc(P(cx - 23, cy - 8, cx + 23, cy + 26), 200, 340, fill=NAVY, width=5 * S)
    _lines(im, f); _blush(im, 110)
    return _finish(full, im)

def yawn():
    full, im = _base(); im = _erase(im)
    def f(d, P):
        for cx, cy in (LE, RE):
            d.line([P(cx - 20, cy + 2), P(cx - 6, cy + 6), P(cx + 6, cy + 6), P(cx + 20, cy + 2)], fill=NAVY, width=4 * S, joint='curve')
    _lines(im, f); _blush(im, 80)
    return _finish(full, im)

def shy():
    full, im = _base(); im = _erase(im, eyes=(False, False), mouth=True)
    def f(d, P):
        x, y = MO
        d.arc(P(x - 8, y - 6, x + 8, y + 6), 20, 160, fill=MOUTH, width=3 * S)
    _lines(im, f); _blush(im, 170, big=True)
    return _finish(full, im)

if __name__ == '__main__':
    cells = []
    for fn in (pout, dizzy, wink, yawn, shy):
        im = fn(); bg = Image.new('RGBA', im.size, (255, 120, 200, 255)); bg.alpha_composite(im)
        cells.append(bg.crop((DX + 90, 170, DX + 300, 320)))
    sheet = Image.new('RGBA', (210 * len(cells), 150))
    for i, c in enumerate(cells): sheet.paste(c, (i * 210, 0))
    sheet.resize((sheet.width * 2, 300), Image.LANCZOS).save('../../../_expr_check.png')
