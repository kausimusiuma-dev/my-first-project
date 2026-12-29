#!/usr/bin/env python3
"""Обложка серии 4: картинка COV (весы, светящееся зёрнышко, золотая гора) + крупный текст слева
в цветах серии (крем и золото с изумрудной обводкой) + золотая стрелка к зёрнышку + плашка.

usage: ep04_thumb.py COV.png OUT.jpg
"""
import sys
from PIL import Image, ImageDraw, ImageFilter
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ep04_gfx as gx


def text_layer(size, lines, x, y, fills, sizes, stroke=12):
    lay = Image.new('RGBA', size, (0, 0, 0, 0))
    sh = Image.new('RGBA', size, (0, 0, 0, 0))
    d, ds = ImageDraw.Draw(lay), ImageDraw.Draw(sh)
    yy = y
    for ln, fill, fs in zip(lines, fills, sizes):
        f = gx.font('InterDisplay-Black.otf', fs)
        ds.text((x + 8, yy + 12), ln, font=f, fill=(0, 0, 0, 170), stroke_width=stroke, stroke_fill=(0, 0, 0, 170))
        d.text((x, yy), ln, font=f, fill=fill, stroke_width=stroke, stroke_fill=gx.EMERALD_D + (255,))
        yy += int(fs * 1.02)
    out = sh.filter(ImageFilter.GaussianBlur(10))
    out.alpha_composite(lay)
    return out


def main():
    src, out = sys.argv[1], sys.argv[2]
    img = Image.open(src).convert('RGB').resize((1920, 1080), Image.LANCZOS).convert('RGBA')
    W, H = img.size
    # лёгкое затемнение неба слева, чтобы текст читался
    m = Image.new('L', (W, 1))
    for x in range(W):
        m.putpixel((x, 0), int(110 * max(0.0, 1 - x / 1000) ** 1.4))
    img.alpha_composite(Image.merge('RGBA', [Image.new('L', (W, H), c) for c in (6, 40, 34)] + [m.resize((W, H))]))
    # свечение вокруг зёрнышка
    img.alpha_composite(gx.glow_layer((W, H), 862, 712, 150, gx.GOLD_L, 1.0))
    t = text_layer((W, H), ['3 SECONDES', '= UNE', 'MONTAGNE ?!'], 46, 40,
                   [gx.CREAM + (255,), gx.GOLD_L + (255,), gx.GOLD_L + (255,)], [150, 150, 150])
    img.alpha_composite(t)
    # золотая стрелка от текста к зёрнышку
    d = ImageDraw.Draw(img)
    import math
    pts = [(470 + 300 * u, 560 + 150 * math.sin(u * math.pi / 2) ** 1.3) for u in [i / 20 for i in range(21)]]
    d.line(pts, fill=gx.EMERALD_D + (255,), width=40, joint='curve')
    d.line(pts, fill=gx.GOLD_L + (255,), width=24, joint='curve')
    tip = (835, 712)
    d.polygon([tip, (752, 662), (752, 762)], fill=gx.GOLD_L + (255,), outline=gx.EMERALD_D + (255,), width=6)
    # плашка внизу
    lay, x, y = gx.pill_layer('7 ACTIONS · HADITHS AUTHENTIQUES', 960, 540, 46)
    img.alpha_composite(lay, (46, H - lay.height - 50))
    img.convert('RGB').save(out, quality=92)
    print(out)


if __name__ == '__main__':
    main()
