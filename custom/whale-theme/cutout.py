import sys
from PIL import Image, ImageFilter
import numpy as np
from collections import deque
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB")
boxes = {"front": (5, 0, 545, 625), "side": (545, 0, 958, 625), "back": (960, 0, 1448, 625)}
for name, box in boxes.items():
    c = np.array(im.crop(box)).astype(int)
    h, w, _ = c.shape
    # background: near-white or the light gray ground shadow, connected to the border
    mx = c.max(axis=2); mn = c.min(axis=2)
    bgish = (mn > 228) | ((mx - mn < 14) & (mn > 200))
    yy = np.arange(h)[:, None].repeat(w, 1)
    bgish |= (yy > 586) & (mn > 150)
    seen = np.zeros((h, w), bool)
    q = deque()
    for x in range(w):
        for y in (0, h - 1):
            if bgish[y, x]: seen[y, x] = True; q.append((y, x))
    for y in range(h):
        for x in (0, w - 1):
            if bgish[y, x] and not seen[y, x]: seen[y, x] = True; q.append((y, x))
    seeds = {"front": [(44, 205)]}.get(name, [])
    for sy, sx in seeds:
        if bgish[sy, sx]: seen[sy, sx] = True; q.append((sy, sx))
    while q:
        y, x = q.popleft()
        for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)):
            ny, nx = y+dy, x+dx
            if 0 <= ny < h and 0 <= nx < w and not seen[ny, nx] and bgish[ny, nx]:
                seen[ny, nx] = True; q.append((ny, nx))
    alpha = np.where(seen, 0, 255).astype(np.uint8)
    a = Image.fromarray(alpha).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
    rgba = Image.fromarray(c.astype(np.uint8)).convert("RGBA"); rgba.putalpha(a)
    bb = rgba.getbbox(); rgba = rgba.crop(bb)
    rgba.save(f"{out}/{name}.png"); print(name, bb, rgba.size)
