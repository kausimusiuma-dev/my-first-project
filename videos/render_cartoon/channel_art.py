#!/usr/bin/env python3
"""Оформление канала «Laisse une trace»: шапка 2560×1440 и значок 800×800 из картинок Lumean.
usage: channel_art.py BANNER.png AVATAR.png OUT_DIR
Пишет шапку (jpg до 6 МБ), значок 800×800 с именем канала по нижней дуге и preview.jpg — как шапка выглядит на ТВ, компьютере и телефоне.
Надписи рисует код (на сгенерированных картинках текста нет)."""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SERIF = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'   # как в прежней шапке
INTER = '/usr/share/fonts/opentype/inter/'
W, H = 2560, 1440
SAFE = (507, 508, 2053, 931)          # видно на всех устройствах (1546×423)
GOLD_TOP, GOLD_BOT = (255, 226, 150), (222, 160, 62)


def gold_text(canvas, xy, text, font, anchor='mm', glow=18):
    """Золотой текст с вертикальным градиентом, тёмной тенью и тёплым свечением."""
    m = Image.new('L', canvas.size, 0)
    ImageDraw.Draw(m).text(xy, text, font=font, fill=255, anchor=anchor)
    return gold_mask(canvas, m, glow)


def arc_mask(size, text, font, cx, cy, R, mid_deg=90):
    """Маска текста по дуге снизу круга: читается слева направо, верх букв смотрит в центр."""
    import math
    m = Image.new('L', size, 0)
    ws = [font.getlength(ch) for ch in text]
    phi = math.radians(mid_deg) + sum(ws) / R / 2
    T = int(font.size * 2.2)
    for ch, w in zip(text, ws):
        pc = phi - w / 2 / R
        tile = Image.new('L', (T, T), 0)
        ImageDraw.Draw(tile).text((T / 2, T / 2), ch, font=font, fill=255, anchor='ms')
        tile = tile.rotate(90 - math.degrees(pc), resample=Image.BICUBIC)
        x, y = cx + R * math.cos(pc), cy + R * math.sin(pc)
        m.paste(255, (round(x - T / 2), round(y - T / 2)), tile)
        phi -= w / R
    return m


def gold_mask(canvas, m, glow=18, shadow_blur=14):
    box = m.getbbox()
    shadow = m.filter(ImageFilter.GaussianBlur(shadow_blur)).point(lambda v: int(v * 0.85))
    canvas.paste((8, 10, 30), (0, 0), shadow)
    halo = m.filter(ImageFilter.GaussianBlur(glow)).point(lambda v: int(v * 0.55))
    canvas.paste((255, 196, 90), (0, 0), halo)
    y0, y1 = box[1], box[3]
    t = np.clip((np.arange(canvas.size[1]) - y0) / max(1, y1 - y0), 0, 1)[:, None]
    grad = (np.array(GOLD_TOP) * (1 - t[..., None]) + np.array(GOLD_BOT) * t[..., None])
    grad = np.broadcast_to(grad, (canvas.size[1], canvas.size[0], 3)).astype(np.uint8)
    canvas.paste(Image.fromarray(grad), (0, 0), m)
    return box


def crescent(size, color=(255, 214, 120)):
    s = size * 4
    im = Image.new('L', (s, s), 0)
    d = ImageDraw.Draw(im)
    d.ellipse((0, 0, s, s), fill=255)
    d.ellipse((int(s * 0.32), int(-s * 0.08), int(s * 1.22), int(s * 0.82)), fill=0)
    m = im.resize((size, size), Image.LANCZOS)
    out = Image.new('RGBA', (size, size), color + (0,))
    out.putalpha(m)
    return out


def banner(src, out):
    im = Image.open(src).convert('RGB')
    k = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    x0, y0 = (im.width - W) // 2, (im.height - H) // 2
    im = im.crop((x0, y0, x0 + W, y0 + H)).filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
    # затемнение за названием, чтобы читалось поверх полок
    yy, xx = np.mgrid[0:H, 0:W]
    cx, cy = W / 2, (SAFE[1] + SAFE[3]) / 2
    r = np.sqrt(((xx - cx) / 760) ** 2 + ((yy - cy) / 260) ** 2)
    dark = np.clip(1 - r, 0, 1) ** 1.4 * 0.62
    a = np.asarray(im).astype(np.float32)
    a = a * (1 - dark[..., None]) + np.array([8, 12, 38]) * dark[..., None]
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    title = ImageFont.truetype(SERIF, 132)
    tw = ImageDraw.Draw(im).textlength('Laisse une trace', font=title)
    moon = 112
    gap = 34
    total = moon + gap + tw
    left = (W - total) / 2
    ty = 688
    gold_text(im, (left + moon + gap, ty), 'Laisse une trace', title, anchor='lm')
    cr = crescent(moon)
    glow = cr.split()[3].filter(ImageFilter.GaussianBlur(16))
    im.paste((255, 196, 90), (int(left), ty - moon // 2), glow)
    im.paste(cr, (int(left), ty - moon // 2), cr)
    d = ImageDraw.Draw(im)
    d.line((W / 2 - 420, 776, W / 2 + 420, 776), fill=(222, 170, 80), width=3)
    sub = ImageFont.truetype(INTER + 'Inter-Medium.otf', 48)
    txt = 'Sadaqa jariya  ·  Savoir utile  ·  Invocations'
    sm = Image.new('L', im.size, 0)
    ImageDraw.Draw(sm).text((W / 2, 838), txt, font=sub, fill=255, anchor='mm')
    im.paste((8, 10, 30), (0, 0), sm.filter(ImageFilter.GaussianBlur(8)).point(lambda v: int(v * 0.9)))
    d.text((W / 2, 838), txt, font=sub, fill=(246, 240, 228), anchor='mm')
    path = os.path.join(out, 'laisse-une-trace_chapka_2560x1440.jpg')
    im.save(path, quality=92)
    return im, path


def avatar(src, out):
    im = Image.open(src).convert('RGB')
    s = min(im.size)
    im = im.crop(((im.width - s) // 2, (im.height - s) // 2, (im.width + s) // 2, (im.height + s) // 2))
    im = im.resize((800, 800), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2, percent=50, threshold=2))
    # чуть уменьшаем, чтобы полумесяц не срезало круглой маской; края — размытый фон той же картинки
    z = 0.86
    inner = im.resize((round(800 * z), round(800 * z)), Image.LANCZOS)
    bg = im.resize((1000, 1000), Image.LANCZOS).crop((100, 100, 900, 900)).filter(ImageFilter.GaussianBlur(24))
    o = (800 - inner.width) // 2
    feather = Image.new('L', inner.size, 0)
    ImageDraw.Draw(feather).rectangle((18, 18, inner.width - 19, inner.height - 19), fill=255)
    bg.paste(inner, (o, o), feather.filter(ImageFilter.GaussianBlur(14)))
    im = bg
    d = ImageDraw.Draw(im)
    d.ellipse((14, 14, 786, 786), outline=(232, 182, 88), width=10)   # золотое кольцо, как у прежнего значка
    # имя канала по нижней дуге внутри кольца, как на прежнем значке
    name = arc_mask(im.size, 'Laisse une trace', ImageFont.truetype(SERIF, 62), 400, 400, 346)
    gold_mask(im, name, glow=10, shadow_blur=7)
    path = os.path.join(out, 'laisse-une-trace_znachok_800.png')
    im.save(path)
    return im, path


def preview(b, a, out):
    """ТВ (весь кадр), компьютер (полоса 2560×423), телефон (1546×423) и круглый значок."""
    tv = b.resize((1280, 720), Image.LANCZOS)
    desk = b.crop((0, SAFE[1], W, SAFE[3])).resize((1280, 212), Image.LANCZOS)
    mob = b.crop(SAFE).resize((773, 212), Image.LANCZOS)
    mask = Image.new('L', (212, 212), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, 211, 211), fill=255)
    av = a.resize((212, 212), Image.LANCZOS)
    P = Image.new('RGB', (1280, 720 + 212 * 2 + 30), (245, 245, 245))
    P.paste(tv, (0, 0)); P.paste(desk, (0, 735)); P.paste(mob, (0, 735 + 227)); P.paste(av, (800, 735 + 227), mask)
    small = a.resize((88, 88), Image.LANCZOS); sm = mask.resize((88, 88))
    P.paste(small, (1040, 735 + 227 + 62), sm)
    path = os.path.join(out, 'preview.jpg')
    P.save(path, quality=88)
    return path


if __name__ == '__main__':
    bsrc, asrc, out = sys.argv[1:4]
    os.makedirs(out, exist_ok=True)
    b, bp = banner(bsrc, out)
    a, ap = avatar(asrc, out)
    print(bp, os.path.getsize(bp)); print(ap, os.path.getsize(ap)); print(preview(b, a, out))
