#!/usr/bin/env python3
"""Обрезка полос (letterbox) и приведение картинок к 1920x1080. usage: prep.py SRC_DIR DST_DIR [ID...]"""
import sys, os, glob
import numpy as np
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]; os.makedirs(dst, exist_ok=True)
ids = sys.argv[3:] or sorted(os.path.splitext(os.path.basename(f))[0] for f in glob.glob(os.path.join(src, '*.png')))
for i in ids:
    im = Image.open(os.path.join(src, i + '.png')).convert('RGB'); a = np.asarray(im).astype(np.float32)
    H, W, _ = a.shape
    def flat(row):  # ровная тёмная полоса: малый разброс и тёмная
        return row.std(axis=(0, 1)).mean() < 7 and row.mean() < 70
    t = 0
    while t < H // 4 and flat(a[t:t + 1]): t += 1
    b = H
    while b > H * 3 // 4 and flat(a[b - 1:b]): b -= 1
    l = 0
    while l < W // 4 and flat(a[:, l:l + 1]): l += 1
    r = W
    while r > W * 3 // 4 and flat(a[:, r - 1:r]): r -= 1
    if t or b < H or l or r < W:
        t += 2 if t else 0; b -= 2 if b < H else 0
    c = im.crop((l, t, r, b)); cw, ch = c.size; R = 16 / 9
    if cw / ch > R:
        nw = int(ch * R); c = c.crop(((cw - nw) // 2, 0, (cw - nw) // 2 + nw, ch))
    else:
        nh = int(cw / R); y0 = (ch - nh) // 2; c = c.crop((0, y0, cw, y0 + nh))
    c.resize((1920, 1080), Image.LANCZOS).save(os.path.join(dst, i + '.jpg'), quality=92)
    print(i, (W, H), 'crop', (l, t, W - r, H - b))
