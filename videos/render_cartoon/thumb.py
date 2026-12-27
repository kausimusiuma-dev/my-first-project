#!/usr/bin/env python3
"""Обложка: картинка 1920x1080 + крупный текст с трещиной + плашка.

usage: thumb.py IN.png OUT.jpg "POUSSIÈRE ?" ["6 ERREURS"] ["СТРОКА НАД КРУПНЫМ ТЕКСТОМ"]
"""
import random, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

INTER = '/usr/share/fonts/opentype/inter/'


def gold_fill(size):
    """Вертикальный градиент: светлое золото сверху, тёмное снизу."""
    w, h = size
    g = Image.new('RGB', (1, h))
    px = g.load()
    for y in range(h):
        u = y / max(h - 1, 1)
        a, b = (255, 244, 196), (230, 150, 32)
        px[0, y] = tuple(int(a[i] + (b[i] - a[i]) * u) for i in range(3))
    return g.resize((w, h))


def main():
    src, out, text = sys.argv[1], sys.argv[2], sys.argv[3]
    pill = sys.argv[4] if len(sys.argv) > 4 and sys.argv[4] else None
    line = sys.argv[5] if len(sys.argv) > 5 else None
    img = Image.open(src).convert('RGB').resize((1920, 1080))
    W, H = img.size
    # тёмная подложка снизу, чтобы текст читался поверх золотых кубиков
    grad = Image.new('L', (1, H), 0); p = grad.load()
    for y in range(H):
        top = 520 if line else 640
        u = max(0, (y - top) / (H - top)); p[0, y] = int(205 * u ** 1.5)
    shade = Image.new('RGB', (W, H), (6, 10, 32))
    img = Image.composite(shade, img, grad.resize((W, H)))

    size = 230
    f = ImageFont.truetype(INTER + 'InterDisplay-Black.otf', size)
    while f.getlength(text) > W - 120:
        size -= 6; f = ImageFont.truetype(INTER + 'InterDisplay-Black.otf', size)
    tw = f.getlength(text)
    x0, base = (W - tw) / 2, H - 70

    mask = Image.new('L', (W, H), 0)
    ImageDraw.Draw(mask).text((x0, base), text, font=f, fill=255, anchor='ls')
    # трещина через буквы
    rnd = random.Random(11)
    crack = Image.new('L', (W, H), 0); dc = ImageDraw.Draw(crack)
    pts, x, y = [], x0 - 10, base - size * 0.45
    while x < x0 + tw + 10:
        pts.append((x, y)); x += rnd.uniform(40, 90); y = base - size * (0.45 + rnd.uniform(-0.17, 0.17))
    dc.line(pts, fill=255, width=9)
    for (ax, ay) in pts[2::3]:
        dc.line([(ax, ay), (ax + rnd.uniform(-30, 30), ay + rnd.uniform(-60, 60))], fill=255, width=5)
    letters = ImageChops.subtract(mask, crack)

    outline = mask.filter(ImageFilter.MaxFilter(25))
    glow = outline.filter(ImageFilter.GaussianBlur(18))
    canvas = img.convert('RGBA')
    canvas.alpha_composite(Image.merge('RGBA', [Image.new('L', (W, H), v) for v in (0, 0, 0)] + [glow.point(lambda v: int(v * 0.85))]))
    canvas.alpha_composite(Image.merge('RGBA', [Image.new('L', (W, H), v) for v in (8, 14, 44)] + [outline]))
    # объём: тёмный слой со сдвигом вниз
    depth = letters.transform((W, H), Image.AFFINE, (1, 0, 0, 0, 1, -7))
    canvas.alpha_composite(Image.merge('RGBA', [Image.new('L', (W, H), v) for v in (150, 82, 10)] + [depth]))
    fill = gold_fill((W, H)).crop((0, 0, W, H))
    gl = Image.new('RGB', (W, H)); gl.paste(gold_fill((W, int(size * 0.8))), (0, int(base - size * 0.78)))
    canvas.alpha_composite(Image.merge('RGBA', list(gl.split()) + [letters]))
    # кубики-осколки, отлетающие от конца слова
    d = ImageDraw.Draw(canvas)
    for _ in range(26):
        cx = x0 + tw + rnd.uniform(-40, 220); cy = base - size * rnd.uniform(0.1, 1.1)
        s = rnd.uniform(8, 26)
        d.rectangle((cx, cy, cx + s, cy + s), fill=(255, 205, 80, int(rnd.uniform(150, 255))), outline=(120, 70, 10, 255), width=2)

    if line:
        ls = 104
        lf = ImageFont.truetype(INTER + 'InterDisplay-Black.otf', ls)
        while lf.getlength(line) > W - 160:
            ls -= 4; lf = ImageFont.truetype(INTER + 'InterDisplay-Black.otf', ls)
        lb = base - size * 0.98 - 22
        lm = Image.new('L', (W, H), 0)
        ImageDraw.Draw(lm).text((W / 2, lb), line, font=lf, fill=255, anchor='ms')
        lo = lm.filter(ImageFilter.MaxFilter(17))
        canvas.alpha_composite(Image.merge('RGBA', [Image.new('L', (W, H), 0)] * 3 + [lo.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.8))]))
        canvas.alpha_composite(Image.merge('RGBA', [Image.new('L', (W, H), v) for v in (8, 14, 44)] + [lo]))
        canvas.alpha_composite(Image.merge('RGBA', [Image.new('L', (W, H), 255)] * 3 + [lm]))

    if pill:
        pf = ImageFont.truetype(INTER + 'InterDisplay-Black.otf', 76)
        pw = pf.getlength(pill); px_, py_, h = 46, 22, 76 * 0.73 + 44
        box = (60, 56, 60 + pw + 2 * px_, 56 + h)
        sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle((box[0], box[1] + 10, box[2], box[3] + 10), radius=int(h / 2), fill=(0, 0, 0, 150))
        canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
        d = ImageDraw.Draw(canvas)
        d.rounded_rectangle(box, radius=int(h / 2), fill=(206, 34, 40, 255), outline=(255, 214, 120, 255), width=4)
        d.text((box[0] + px_, box[3] - py_), pill, font=pf, fill=(255, 255, 255), anchor='ls')
    canvas.convert('RGB').save(out, quality=92)
    print(out, 'text size', size)


if __name__ == '__main__':
    main()
