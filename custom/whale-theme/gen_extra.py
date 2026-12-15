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
KB = (92, 392, 430, 438)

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
                water(d, x, y, 4 + (k % 3) * 2, alpha=1 - q * 0.7)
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
