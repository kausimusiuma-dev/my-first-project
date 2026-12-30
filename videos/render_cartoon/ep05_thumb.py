#!/usr/bin/env python3
"""Обложка серии 5: картинка COV (слева шторм и молния, справа расступившееся море и дорога к восходу)
+ крупный текст слева « AUCUNE ISSUE ?! » (крем и янтарь с тёмно-бирюзовой обводкой)
+ янтарная стрелка к солнцу в конце дороги + плашка « 5 PROPHÈTES · CORAN & SUNNA ».

usage: ep05_thumb.py COV.png OUT.jpg
"""
import math, os, sys
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ep05_gfx as gx


def text_layer(size, lines, x, y, fills, sizes, stroke=13):
    lay = Image.new('RGBA', size, (0, 0, 0, 0))
    sh = Image.new('RGBA', size, (0, 0, 0, 0))
    d, ds = ImageDraw.Draw(lay), ImageDraw.Draw(sh)
    yy = y
    for ln, fill, fs in zip(lines, fills, sizes):
        f = gx.font('InterDisplay-Black.otf', fs)
        ds.text((x + 8, yy + 12), ln, font=f, fill=(0, 0, 0, 180), stroke_width=stroke, stroke_fill=(0, 0, 0, 180))
        d.text((x, yy), ln, font=f, fill=fill, stroke_width=stroke, stroke_fill=gx.TEAL_D + (255,))
        yy += int(fs * 1.02)
    out = sh.filter(ImageFilter.GaussianBlur(10))
    out.alpha_composite(lay)
    return out


def main():
    src, out = sys.argv[1], sys.argv[2]
    img = Image.open(src).convert('RGB').resize((1920, 1080), Image.LANCZOS).convert('RGBA')
    W, H = img.size
    m = Image.new('L', (W, 1))
    for x in range(W):
        m.putpixel((x, 0), int(120 * max(0.0, 1 - x / 1000) ** 1.4))
    img.alpha_composite(Image.merge('RGBA', [Image.new('L', (W, H), c) for c in (4, 14, 30)] + [m.resize((W, H))]))
    sun = (1441, 524)
    img.alpha_composite(gx.glow_layer((W, H), sun[0], sun[1], 170, gx.AMBER_L, 0.9))
    t = text_layer((W, H), ['AUCUNE', 'ISSUE ?!'], 50, 36, [gx.CREAM + (255,), gx.AMBER_L + (255,)], [178, 178])
    img.alpha_composite(t)
    d = ImageDraw.Draw(img)
    pts = [(560 + 760 * u, 470 + 90 * math.sin(u * math.pi) - 20 * u) for u in [i / 24 for i in range(25)]]
    d.line(pts, fill=gx.TEAL_D + (255,), width=40, joint='curve')
    d.line(pts, fill=gx.AMBER_L + (255,), width=24, joint='curve')
    tip = (1372, 452)
    d.polygon([tip, (1290, 404), (1300, 500)], fill=gx.AMBER_L + (255,), outline=gx.TEAL_D + (255,), width=6)
    lay, x, y = gx.pill_layer('5 PROPHÈTES · CORAN & SUNNA', 960, 540, 48)
    img.alpha_composite(lay, (46, H - lay.height - 50))
    img.convert('RGB').save(out, quality=92)
    print(out)


if __name__ == '__main__':
    main()
