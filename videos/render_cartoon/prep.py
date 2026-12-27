#!/usr/bin/env python3
"""Срезает тёмные полосы сверху/снизу (letterbox), если модель их нарисовала, и приводит картинку к 1920x1080.
Полоса — ровная по цвету лента у края с резкой границей, или 40+ строк почти идеально ровного цвета;\nтёмный фон самой картинки (звёзды, шум, градиент) не трогаем.
usage: prep.py SRC_DIR DST_DIR [ID...]"""
import sys, os, glob
import numpy as np
from PIL import Image


def bar_len(a):
    """Длина полосы у верхнего края (0 — полосы нет). a: H×W×3 float."""
    H = a.shape[0]; L = H // 4
    rs = a[:L].std(axis=1).mean(axis=1)                         # разброс цвета внутри строки
    D = np.abs(np.diff(a[:L + 1], axis=0)).mean(axis=(1, 2))   # D[y]: разница строки y+1 и y
    for y in range(15, L - 1):
        if rs[y] > 6.5:
            return 0
        if D[y] > 10 and D[:y - 1].mean() < 1.6:
            return y + 1
    return 0


def flat_run(a):
    """Сколько строк у верхнего края почти идеально ровного цвета (мягкая полоса без резкой границы)."""
    rs = a[:a.shape[0] // 4].std(axis=1).mean(axis=1)
    n = 0
    while n < len(rs) and rs[n] < 2.0:
        n += 1
    if n < 40:
        return 0
    while n < len(rs) and rs[n] < 6.0:  # мягкий переход от полосы к картинке тоже срезаем
        n += 1
    return n


def main():
    src, dst = sys.argv[1], sys.argv[2]; os.makedirs(dst, exist_ok=True)
    ids = sys.argv[3:] or sorted(os.path.splitext(os.path.basename(f))[0] for f in glob.glob(os.path.join(src, '*.png')))
    for i in ids:
        im = Image.open(os.path.join(src, i + '.png')).convert('RGB')
        a = np.asarray(im).astype(np.float32)
        W, H = im.size
        t = max(bar_len(a), flat_run(a)); b = max(bar_len(a[::-1]), flat_run(a[::-1]))
        t = t + 2 if t else 0; b = b + 2 if b else 0
        c = im.crop((0, t, W, H - b)); cw, ch = c.size; R = 16 / 9
        if cw / ch > R:
            nw = int(ch * R); c = c.crop(((cw - nw) // 2, 0, (cw - nw) // 2 + nw, ch))
        else:
            nh = int(cw / R); y0 = (ch - nh) // 2; c = c.crop((0, y0, cw, y0 + nh))
        c.resize((1920, 1080), Image.LANCZOS).save(os.path.join(dst, i + '.jpg'), quality=92)
        if t or b:
            print(i, 'полосы сверху/снизу', t, b)


if __name__ == '__main__':
    main()
