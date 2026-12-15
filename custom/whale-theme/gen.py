import math, os, json, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from faces import closed_face

OUT = sys.argv[1]
os.makedirs(OUT + '/assets', exist_ok=True)
C = 400; SS = 2; CW = C * SS            # final canvas 400px, drawn at 2x
CHAR_H = 300; BASE_Y = 385               # character height and feet baseline (final px)
FPS = 12; DUR = int(1000 / FPS)
FONT = 'C:/Windows/Fonts/arialbd.ttf'
NAVY = (40, 44, 96, 255); BLUE = (70, 130, 230, 255); LIGHT = (180, 215, 255, 255)

def load(p):
    im = Image.open(p).convert('RGBA'); s = CHAR_H * SS / im.height
    return im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)

FRONT = load('front.png'); BLINK = load('front-blink.png'); SLEEP = load('front-sleep.png'); SIDE = load('side.png')
# happy face: ^ ^ eyes with open mouth
def happy_face():
    full = Image.open('front.png').convert('RGBA'); f = full.crop((50, 0, full.width, full.height))
    skin = f.getpixel((190, 245))[:3]
    m = Image.new('L', f.size, 0); md = ImageDraw.Draw(m)
    md.ellipse((109, 210, 171, 274), fill=255); md.ellipse((205, 207, 262, 266), fill=255)
    out = Image.composite(Image.new('RGBA', f.size, skin + (255,)), f, m.filter(ImageFilter.GaussianBlur(2.5)))
    S = 4; ln = Image.new('RGBA', (f.width*S, f.height*S), (0,0,0,0)); d = ImageDraw.Draw(ln)
    sc = lambda b: tuple(v*S for v in b)
    d.arc(sc((118, 232, 164, 270)), 200, 340, fill=NAVY, width=5*S)
    d.arc(sc((212, 226, 258, 264)), 200, 340, fill=NAVY, width=5*S)
    out.alpha_composite(ln.resize(f.size, Image.LANCZOS))
    bl = Image.new('RGBA', f.size, (0,0,0,0)); bd = ImageDraw.Draw(bl)
    bd.ellipse((110, 266, 152, 288), fill=(255, 140, 150, 120)); bd.ellipse((226, 260, 268, 282), fill=(255, 140, 150, 120))
    out.alpha_composite(bl.filter(ImageFilter.GaussianBlur(4)))
    full.paste(out, (50, 0)); return full
import expr
FIT = lambda im: im.resize((round(im.width * CHAR_H*SS/im.height), CHAR_H*SS), Image.LANCZOS)
POUT, DIZZY, WINK, YAWN, SHY = [FIT(f()) for f in (expr.pout, expr.dizzy, expr.wink, expr.yawn, expr.shy)]
BACK = load('back.png')
HAPPY = (lambda im: im.resize((round(im.width * CHAR_H*SS/im.height), CHAR_H*SS), Image.LANCZOS))(happy_face())

def canvas(): return Image.new('RGBA', (CW, CW), (0, 0, 0, 0))

def place(cv, spr, dx=0, dy=0, sx=1.0, sy=1.0, ang=0.0, pivot=(0.5, 1.0), flip=False):
    """Draw sprite with feet at canvas bottom-center, scaled/rotated around pivot (fraction of sprite)."""
    if flip: spr = spr.transpose(Image.FLIP_LEFT_RIGHT)
    w, h = spr.size
    px, py = pivot[0] * w, pivot[1] * h
    # pivot location on canvas
    cx = CW / 2 + dx * SS + (px - w / 2) * sx
    cy = BASE_Y * SS + dy * SS - (h - py) * sy
    a = math.radians(ang); ca, sa = math.cos(a), math.sin(a)
    # inverse affine: canvas (X,Y) -> sprite (x,y)
    # forward: X = cx + ca*sx*(x-px) - sa*sy*(y-py); Y = cy + sa*sx*(x-px) + ca*sy*(y-py)
    A = ca / sx; B = sa / sx; D = -sa / sy; E = ca / sy
    coeffs = (A, B, px - A * cx - B * cy, D, E, py - D * cx - E * cy)
    layer = spr.transform((CW, CW), Image.AFFINE, coeffs, resample=Image.BICUBIC)
    cv.alpha_composite(layer)

def font(sz): return ImageFont.truetype(FONT, int(sz * SS))
def P(*v): return tuple(x * SS for x in v)

def text(cv, xy, s, sz, fill, alpha=1.0, stroke=NAVY, sw=3):
    d = ImageDraw.Draw(cv); f = font(sz)
    fl = fill[:3] + (int(fill[3] * alpha),); st = stroke[:3] + (int(stroke[3] * alpha),)
    d.text(P(*xy), s, font=f, fill=fl, stroke_width=sw * SS, stroke_fill=st, anchor='mm')

def overlay(cv, fn):
    lay = canvas(); fn(ImageDraw.Draw(lay), lay); cv.alpha_composite(lay)

def star(d, x, y, r, fill, alpha=1.0):
    pts = []
    for i in range(8):
        rr = r if i % 2 == 0 else r * 0.35
        a = math.pi / 4 * i - math.pi / 2
        pts.append(((x + rr * math.cos(a)) * SS, (y + rr * math.sin(a)) * SS))
    d.polygon(pts, fill=fill[:3] + (int(255 * alpha),))

def bubble(d, x, y, r, alpha=1.0, fill=(255, 255, 255)):
    d.ellipse(P(x - r, y - r, x + r, y + r), fill=fill + (int(235 * alpha),), outline=NAVY[:3] + (int(255 * alpha),), width=3 * SS)

def water(d, x, y, r, alpha=1.0):
    d.ellipse(P(x - r, y - r, x + r, y + r), fill=(120, 180, 255, int(220 * alpha)), outline=NAVY[:3] + (int(230 * alpha),), width=2 * SS)
    d.ellipse(P(x - r * .45, y - r * .55, x - r * .05, y - r * .15), fill=(255, 255, 255, int(230 * alpha)))

def mini_whale(d, x, y, s, alpha=1.0, face=1):
    a = int(255 * alpha); body = (60, 110, 210, a); belly = (210, 230, 255, a); ol = NAVY[:3] + (a,)
    d.ellipse(P(x - 14*s, y - 9*s, x + 14*s, y + 9*s), fill=body, outline=ol, width=2*SS)
    d.chord(P(x - 11*s, y - 2*s, x + 11*s, y + 9*s), 0, 180, fill=belly)
    tx = x - 14*s*face
    d.polygon([P(tx, y), P(tx - 9*s*face, y - 8*s), P(tx - 9*s*face, y + 6*s)], fill=body, outline=ol)
    d.ellipse(P(x + 6*s*face - 2*s, y - 4*s, x + 6*s*face + 2*s, y), fill=ol)

def save(name, frames, dur=DUR):
    fr = [f.resize((C, C), Image.LANCZOS) for f in frames]
    name = name.replace('.apng', '.webp')
    fr[0].save(f'{OUT}/assets/{name}', format='WEBP', save_all=True, append_images=fr[1:],
               duration=dur, loop=0, quality=90, alpha_quality=100, method=4, allow_mixed=False)
    print(name, len(fr), os.path.getsize(f'{OUT}/assets/{name}') // 1024, 'KB')

def breath(t, amp=0.012): return 1 + amp * math.sin(2 * math.pi * t)

# ---------------- states ----------------
def idle():
    n = 48; out = []
    for i in range(n):
        t = i / 24; cv = canvas()
        spr = BLINK if i in (40, 41) else FRONT
        b = breath(t)
        place(cv, spr, sx=1 / b ** 0.5, sy=b, ang=1.2 * math.sin(2 * math.pi * i / n))
        out.append(cv)
    save('whale-idle.apng', out)

def idle_look():  # random idle: tail-wag sway + little hum notes
    n = 48; out = []
    for i in range(n):
        t = i / n; cv = canvas()
        place(cv, FRONT, ang=4 * math.sin(2 * math.pi * t * 2), sy=breath(t * 2))
        def fx(d, lay):
            for k in range(2):
                p = (t + k * 0.5) % 1
                text(lay, (300 + 15 * math.sin(p * 6), 140 - 60 * p), '♪', 30, BLUE, alpha=1 - p, sw=2)
        overlay(cv, fx); out.append(cv)
    save('whale-idle-hum.apng', out)

def thinking():
    n = 36; out = []
    for i in range(n):
        t = i / n; cv = canvas()
        place(cv, FRONT, ang=-3 + 2 * math.sin(2 * math.pi * t), sy=breath(t))
        def fx(d, lay):
            bubble(d, 286, 118, 7); bubble(d, 304, 92, 11)
            d.ellipse(P(300, 20, 392, 78), fill=(255, 255, 255, 240), outline=NAVY, width=3 * SS)
            for k in range(3):
                on = (i // 6) % 4 > k
                r = 6 if on else 4
                d.ellipse(P(326 + k * 20 - r, 49 - r, 326 + k * 20 + r, 49 + r), fill=(NAVY if on else (170, 180, 210, 255)))
        overlay(cv, fx); out.append(cv)
    save('whale-thinking.apng', out)

GLYPHS = ['</>', '{ }', '01', '=>', ';', '#']
def typing():
    n = 24; out = []
    for i in range(n):
        t = i / n; cv = canvas()
        hop = abs(math.sin(2 * math.pi * t * 2)) * 6
        place(cv, FRONT, dy=-hop, sy=1 - 0.015 * math.cos(4 * math.pi * t))
        def fx(d, lay):
            for k in range(4):
                p = (t + k / 4) % 1
                x = [70, 330, 95, 310][k] + 10 * math.sin(p * 7)
                text(lay, (x, 230 - 150 * p), GLYPHS[k], 22, LIGHT, alpha=min(1, 2 * (1 - p)), stroke=BLUE, sw=2)
        overlay(cv, fx); out.append(cv)
    save('whale-working.apng', out)

def juggling(count=3, name='whale-juggling.apng', speed=1):
    n = 36; out = []
    for i in range(n):
        t = i / n; cv = canvas()
        def orbit(front_layer):
            def fx(d, lay):
                for k in range(count):
                    a = 2 * math.pi * (t * speed + k / count)
                    infront = math.sin(a) > 0
                    if infront != front_layer: continue
                    x = 200 + 120 * math.cos(a); y = 58 + 22 * math.sin(a)
                    s = 1.0 + 0.25 * math.sin(a)
                    mini_whale(d, x, y, s, face=-1 if math.cos(a) > 0 else 1) if k % 2 == 0 else water(d, x, y, 12 * s)
            return fx
        overlay(cv, orbit(False))
        place(cv, FRONT, dy=-3 * abs(math.sin(2 * math.pi * t * 2)), ang=2 * math.sin(2 * math.pi * t))
        overlay(cv, orbit(True)); out.append(cv)
    save(name, out)

def happy():
    n = 30; out = []
    for i in range(n):
        t = i / n; cv = canvas()
        ph = (t * 2) % 1; jump = max(0, math.sin(math.pi * ph)) * 38
        squash = 1 - 0.06 * max(0, math.cos(math.pi * ph)) ** 8
        place(cv, HAPPY, dy=-jump, sy=squash, sx=1 / squash ** 0.5)
        def fx(d, lay):
            for k, (x, y) in enumerate([(70, 110), (330, 90), (50, 230), (350, 210), (200, 40)]):
                p = (t * 2 + k * 0.23) % 1
                star(d, x, y, 6 + 10 * math.sin(math.pi * p), (255, 205, 60), alpha=math.sin(math.pi * p))
        overlay(cv, fx); out.append(cv)
    save('whale-happy.apng', out)

def error():
    n = 24; out = []
    for i in range(n):
        t = i / n; cv = canvas()
        shake = 7 * math.sin(2 * math.pi * t * 4) * (1 if t < 0.5 else 0.3)
        place(cv, FRONT, dx=shake, ang=-shake * 0.3)
        def fx(d, lay):
            p = t
            # sweat drop sliding
            x, y = 285, 150 + 30 * p
            d.polygon([P(x, y - 22), P(x - 10, y), P(x + 10, y)], fill=(140, 200, 255, 230))
            d.ellipse(P(x - 10, y - 10, x + 10, y + 10), fill=(140, 200, 255, 230), outline=NAVY, width=2 * SS)
            text(lay, (330 + shake * 0.5, 70), '!?', 46, (255, 90, 90, 255), sw=4)
        overlay(cv, fx); out.append(cv)
    save('whale-error.apng', out)

def notification():
    n = 24; out = []
    for i in range(n):
        t = i / n; cv = canvas()
        hop = abs(math.sin(2 * math.pi * t * 2)) * 12
        place(cv, FRONT, dy=-hop, ang=3 * math.sin(2 * math.pi * t * 2))
        def fx(d, lay):
            s = 1 + 0.12 * math.sin(2 * math.pi * t * 4)
            r = 30 * s
            d.ellipse(P(330 - r, 70 - r, 330 + r, 70 + r), fill=(255, 215, 70, 250), outline=NAVY, width=3 * SS)
            text(lay, (330, 72), '!', 40 * s, (255, 255, 255, 255), sw=3)
        overlay(cv, fx); out.append(cv)
    save('whale-notification.apng', out)

def sleeping():
    n = 48; out = []
    for i in range(n):
        t = i / n; cv = canvas()
        b = breath(t, 0.02)
        place(cv, SLEEP, sx=1 / b ** 0.5, sy=b * 0.97, ang=6 + 1.5 * math.sin(2 * math.pi * t))
        def fx(d, lay):
            for k in range(3):
                p = (t + k / 3) % 1
                text(lay, (285 + 50 * p, 160 - 120 * p), 'Z', 18 + 22 * p, (190, 215, 255, 255), alpha=math.sin(math.pi * p), sw=3)
        overlay(cv, fx); out.append(cv)
    save('whale-sleeping.apng', out)

def roam():  # side view faces left; theme declares roamFlipAssets
    n = 16; out = []
    for i in range(n):
        t = i / n; cv = canvas()
        place(cv, SIDE, dy=-abs(math.sin(2 * math.pi * t)) * 8, ang=2.5 * math.sin(2 * math.pi * t))
        out.append(cv)
    save('whale-walk.apng', out)

def poke():
    n = 24; out = []
    for i in range(n):
        t = i / n; cv = canvas()
        k = math.exp(-4 * t) * math.sin(2 * math.pi * t * 3)
        place(cv, HAPPY if i < 14 else FRONT, sx=1 + 0.08 * k, sy=1 - 0.08 * k)
        def fx(d, lay):
            if i < 14: text(lay, (320, 90), '!', 40, (255, 120, 150, 255), alpha=1 - i / 14, sw=3)
        overlay(cv, fx); out.append(cv)
    save('whale-poke.apng', out)

def drag():
    n = 24; out = []
    for i in range(n):
        t = i / n; cv = canvas()
        place(cv, FRONT, dy=-10, ang=8 * math.sin(2 * math.pi * t), pivot=(0.5, 0.05))
        out.append(cv)
    save('whale-drag.apng', out)

PINK = (255, 120, 160, 255)

def heart(d, x, y, r, alpha=1.0, col=PINK):
    a = int(255 * alpha); c = col[:3] + (a,)
    d.ellipse(P(x - r, y - r * .9, x, y + r * .1), fill=c)
    d.ellipse(P(x, y - r * .9, x + r, y + r * .1), fill=c)
    d.polygon([P(x - r * .97, y - r * .25), P(x + r * .97, y - r * .25), P(x, y + r)], fill=c)

def anger(d, x, y, r, alpha=1.0):
    c = (235, 60, 70, int(255 * alpha))
    for ang in range(4):
        a = math.pi / 2 * ang + math.pi / 4
        cx, cy = x + r * .55 * math.cos(a), y + r * .55 * math.sin(a)
        d.arc(P(cx - r * .45, cy - r * .45, cx + r * .45, cy + r * .45),
              math.degrees(a) + 100, math.degrees(a) + 260, fill=c, width=4 * SS)

# keyboard held at hand height, drawn on a copy of the sprite so it moves with her
KB = (84, 372, 440, 448)

def with_keyboard(spr, frame, n):
    im = spr.copy(); d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = KB
    d.rounded_rectangle((x0, y0, x1, y1), radius=10, fill=(225, 232, 245, 255), outline=NAVY, width=4)
    cols, rows = 12, 3
    kw = (x1 - x0 - 20) / cols; kh = (y1 - y0 - 14) / rows
    rnd = (frame * 7919) % 97
    for r in range(rows):
        for c in range(cols):
            lit = ((r * cols + c) * 31 + frame * 17) % 23 < 2
            kx = x0 + 10 + c * kw; ky = y0 + 7 + r * kh
            d.rounded_rectangle((kx + 1, ky + 1, kx + kw - 2, ky + kh - 2), radius=3,
                                fill=(120, 180, 255, 255) if lit else (250, 252, 255, 255), outline=(150, 160, 190, 255))
    return im

def typing_along():
    n = 12; out = []
    for i in range(n):
        t = i / n; cv = canvas()
        place(cv, with_keyboard(FRONT, i, n), dy=-abs(math.sin(2 * math.pi * t * 2)) * 3,
              sy=1 - 0.012 * math.cos(4 * math.pi * t))
        out.append(cv)
    save('whale-typing-along.apng', out, dur=70)

def working_kb():
    n = 24; out = []
    for i in range(n):
        t = i / n; cv = canvas()
        place(cv, with_keyboard(FRONT, i, n), dy=-abs(math.sin(2 * math.pi * t * 2)) * 4)
        def fx(d, lay):
            for k in range(4):
                p = (t + k / 4) % 1
                x = [60, 340, 85, 320][k] + 10 * math.sin(p * 7)
                text(lay, (x, 230 - 150 * p), GLYPHS[k], 22, LIGHT, alpha=min(1, 2 * (1 - p)), stroke=BLUE, sw=2)
        overlay(cv, fx); out.append(cv)
    save('whale-working.apng', out)

def dance():
    n = 32; out = []
    for i in range(n):
        t = i / n; cv = canvas()
        sw = math.sin(2 * math.pi * t * 2)
        place(cv, HAPPY if (i // 8) % 2 else FRONT, dx=10 * sw, dy=-abs(sw) * 10, ang=-8 * sw)
        def fx(d, lay):
            for k in range(3):
                p = (t * 2 + k / 3) % 1
                text(lay, ([70, 330, 200][k] + 12 * math.sin(p * 9), 150 - 90 * p),
                     '♪' if k % 2 else '♫', 30, BLUE, alpha=math.sin(math.pi * p), sw=2)
        overlay(cv, fx); out.append(cv)
    save('whale-dance.apng', out)

def spout():
    n = 30; out = []
    for i in range(n):
        t = i / n; cv = canvas()
        up = math.sin(math.pi * min(1, t * 1.6))
        place(cv, HAPPY if t > 0.15 else FRONT, sy=1 + 0.03 * up, sx=1 - 0.015 * up)
        def fx(d, lay):
            if t < 0.12: return
            p = (t - 0.12) / 0.88
            for k in range(14):
                side = -1 if k % 2 else 1
                v = 0.6 + (k % 5) * 0.12; spread = (k % 7) * 9 + 6
                q = p * 1.4 - k * 0.04
                if not 0 < q < 1: continue
                x = 200 + side * spread * q * 1.6
                y = 82 - 120 * v * q + 150 * q * q
                water(d, x, y, 7 + (k % 3) * 3, alpha=1 - q * 0.7)
        overlay(cv, fx); out.append(cv)
    save('whale-spout.apng', out)

def hearts():
    n = 30; out = []
    for i in range(n):
        t = i / n; cv = canvas()
        place(cv, HAPPY, ang=3 * math.sin(2 * math.pi * t), sy=breath(t))
        def fx(d, lay):
            for k in range(5):
                p = (t + k / 5) % 1
                heart(d, [80, 320, 120, 290, 200][k] + 14 * math.sin(p * 8), 220 - 190 * p,
                      8 + 8 * p, alpha=math.sin(math.pi * p))
        overlay(cv, fx); out.append(cv)
    save('whale-hearts.apng', out)

def wink_anim():
    n = 24; out = []
    for i in range(n):
        t = i / n; cv = canvas()
        on = 4 <= i < 18
        place(cv, WINK if on else FRONT, ang=-5 * math.sin(math.pi * min(1, max(0, (i - 2) / 18))))
        def fx(d, lay):
            if on: star(d, 120, 150, 6 + 8 * math.sin(math.pi * (i - 4) / 14), (255, 205, 60))
        overlay(cv, fx); out.append(cv)
    save('whale-wink.apng', out)

def turnaround():
    seq = [FRONT, SIDE, BACK, SIDE, FRONT]
    flips = [False, False, False, True, False]
    n = 40; out = []
    for i in range(n):
        t = i / n; cv = canvas()
        seg = min(3, int(t * 4)); u = t * 4 - seg
        # squash out of current view, then into the next one
        if u < 0.5: spr, fl, sx = seq[seg], flips[seg], max(0.12, math.cos(math.pi * u))
        else: spr, fl, sx = seq[seg + 1], flips[seg + 1], max(0.12, -math.cos(math.pi * u))
        place(cv, spr, sx=sx, dy=-6 * math.sin(math.pi * u), flip=fl)
        out.append(cv)
    for _ in range(6): out.append(out[-1])
    save('whale-turnaround.apng', out)

def yawn_anim():
    n = 30; out = []
    for i in range(n):
        t = i / n; cv = canvas()
        st = math.sin(math.pi * t)
        place(cv, YAWN if 0.15 < t < 0.85 else FRONT, sy=1 + 0.06 * st, sx=1 - 0.03 * st)
        def fx(d, lay):
            if 0.25 < t < 0.85: text(lay, (300, 140 - 30 * (t - 0.25)), '~', 34, LIGHT, alpha=math.sin(math.pi * (t - 0.25) / 0.6), stroke=BLUE, sw=2)
        overlay(cv, fx); out.append(cv)
    save('whale-yawn.apng', out)

def shy_anim():
    n = 30; out = []
    for i in range(n):
        t = i / n; cv = canvas()
        place(cv, SHY, ang=6 * math.sin(2 * math.pi * t), dx=4 * math.sin(2 * math.pi * t))
        def fx(d, lay):
            p = (t * 1.5) % 1
            heart(d, 300 + 8 * math.sin(p * 6), 140 - 60 * p, 9, alpha=math.sin(math.pi * p))
        overlay(cv, fx); out.append(cv)
    save('whale-shy.apng', out)

def pout_anim():
    n = 24; out = []
    for i in range(n):
        t = i / n; cv = canvas()
        sh = 4 * math.sin(2 * math.pi * t * 3) * (1 - t)
        place(cv, POUT, dx=sh, sy=1 - 0.02 * math.sin(math.pi * t), sx=1 + 0.02 * math.sin(math.pi * t))
        def fx(d, lay):
            anger(d, 300, 110, 22 + 3 * math.sin(2 * math.pi * t * 2))
        overlay(cv, fx); out.append(cv)
    save('whale-pout.apng', out)

def dizzy_anim():
    n = 30; out = []
    for i in range(n):
        t = i / n; cv = canvas()
        place(cv, DIZZY, ang=7 * math.sin(2 * math.pi * t * 1.5), dx=5 * math.sin(2 * math.pi * t))
        def fx(d, lay):
            for k in range(3):
                a = 2 * math.pi * (t * 1.5 + k / 3)
                star(d, 200 + 70 * math.cos(a), 78 + 14 * math.sin(a), 9, (255, 205, 60))
        overlay(cv, fx); out.append(cv)
    save('whale-dizzy.apng', out)

ONLY = set(sys.argv[2:])
ALL = [idle, idle_look, thinking, working_kb, juggling, happy, error, notification, sleeping, roam, poke, drag,
       typing_along, dance, spout, hearts, wink_anim, turnaround, yawn_anim, shy_anim, pout_anim, dizzy_anim]
for f in ALL:
    if not ONLY or f.__name__ in ONLY:
        f()
if not ONLY or 'conducting' in ONLY:
    juggling(count=5, name='whale-conducting.apng', speed=1.5)

cv = canvas(); place(cv, FRONT); bb = [v / SS for v in cv.getbbox()]
print('idle bbox', bb)
json.dump(bb, open(OUT + '/_bbox.json', 'w'))
