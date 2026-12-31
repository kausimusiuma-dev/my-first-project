#!/usr/bin/env python3
"""Обложка серии 6: картинка COV (слева фейерверк над пустым городом, справа серебряные песочные часы и полумесяц)
+ крупный текст « NOUVEL AN ?! » (иней и золото с тёмно-синей обводкой) + плашка « 5 MOTS QUI CHANGENT TOUT ».

usage: ep06_thumb.py COV.png OUT.jpg
"""
import os, sys
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ep06_gfx as E
import ep05_gfx as gx


def text_layer(size, lines, x, y, fills, sizes, stroke=13):
    lay = Image.new('RGBA', size, (0, 0, 0, 0))
    sh = Image.new('RGBA', size, (0, 0, 0, 0))
    d, ds = ImageDraw.Draw(lay), ImageDraw.Draw(sh)
    yy = y
    for ln, fill, fs in zip(lines, fills, sizes):
        f = gx.font('InterDisplay-Black.otf', fs)
        ds.text((x + 8, yy + 12), ln, font=f, fill=(0, 0, 0, 180), stroke_width=stroke, stroke_fill=(0, 0, 0, 180))
        d.text((x, yy), ln, font=f, fill=fill, stroke_width=stroke, stroke_fill=E.NAVY_D + (255,))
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
        m.putpixel((x, 0), int(130 * max(0.0, 1 - x / 1100) ** 1.3))
    img.alpha_composite(Image.merge('RGBA', [Image.new('L', (W, H), c) for c in (6, 10, 32)] + [m.resize((W, H))]))
    t = text_layer((W, H), ['NOUVEL', 'AN ?!'], 56, 40, [E.FROST + (255,), E.GOLD + (255,)], [190, 190])
    img.alpha_composite(t)
    lay, x, y = gx.pill_layer('5 MOTS QUI CHANGENT TOUT', 960, 540, 56)
    img.alpha_composite(lay, (52, H - lay.height - 56))
    img.convert('RGB').save(out, quality=92)
    print(out)


if __name__ == '__main__':
    main()
