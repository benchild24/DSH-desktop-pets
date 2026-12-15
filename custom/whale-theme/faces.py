from PIL import Image, ImageDraw, ImageFilter
S = 4  # supersample for line art
DX = 50
def closed_face(full, mouth=True, blush=True):
    full = full.convert('RGBA'); res = full.copy()
    res.paste(_closed(full.crop((DX, 0, full.width, full.height)), mouth, blush), (DX, 0))
    return res
def _closed(im, mouth=True, blush=True):
    im = im.convert('RGBA')
    skin = im.getpixel((190, 245))[:3]
    mask = Image.new('L', im.size, 0); md = ImageDraw.Draw(mask)
    md.ellipse((109, 210, 171, 274), fill=255)
    md.ellipse((205, 207, 262, 266), fill=255)
    if mouth: md.ellipse((168, 264, 210, 297), fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(2.5))
    out = Image.composite(Image.new('RGBA', im.size, skin + (255,)), im, mask)
    W, H = im.size
    ln = Image.new('RGBA', (W*S, H*S), (0,0,0,0)); d = ImageDraw.Draw(ln)
    navy = (40, 40, 80, 255)
    sc = lambda b: tuple(v*S for v in b)
    d.arc(sc((116, 222, 166, 262)), 15, 165, fill=navy, width=4*S)
    d.arc(sc((210, 215, 262, 257)), 15, 165, fill=navy, width=4*S)
    d.line(sc((119, 244, 110, 248)), fill=navy, width=3*S)
    d.line(sc((259, 238, 268, 242)), fill=navy, width=3*S)
    if mouth: d.arc(sc((180, 276, 198, 290)), 20, 160, fill=(170, 80, 90, 255), width=3*S)
    out.alpha_composite(ln.resize((W, H), Image.LANCZOS))
    if blush:
        bl = Image.new('RGBA', im.size, (0,0,0,0)); bd = ImageDraw.Draw(bl)
        bd.ellipse((112, 268, 150, 286), fill=(255, 150, 160, 90)); bd.ellipse((228, 262, 266, 280), fill=(255, 150, 160, 90))
        out.alpha_composite(bl.filter(ImageFilter.GaussianBlur(4)))
    return out
if __name__ == '__main__':
    f = Image.open('front.png')
    closed_face(f).save('front-sleep.png')
    closed_face(f, mouth=False, blush=False).save('front-blink.png')
    # happy ^^ eyes: upward arcs, keep open mouth
    im = closed_face(f, mouth=False, blush=True)
    print('ok')
