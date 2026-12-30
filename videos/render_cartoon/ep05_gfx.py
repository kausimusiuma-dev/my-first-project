#!/usr/bin/env python3
"""Графика серии 5 «Quand tout semblait perdu… 5 prophètes» — нарочно другая, чем в сериях 3 и 4.

Серия 3: ночь, тёмные плашки, 6 плиток. Серия 4: светлый песок, изумруд, золото, весы, печать.
Серия 5: «из мрака к свету» — ночной горизонт, солнце, которое с каждой историей встаёт выше,
ряд из 5 огоньков (5 выходов), плашки из тёмно-бирюзового «стекла» с янтарной каймой,
источник — лента-закладка, свисающая сверху справа, арабский текст — на «пергаменте»,
субтитры белые, текущее слово на янтарной подложке. Частицы под историю: дождь, искры,
лепестки, пылинки в луче, брызги, пузырьки. Стыки кадров — свет, поднимающийся снизу вверх.

Всё рисует код (PIL), без затрат. Подписи на экране — только по-французски.
usage (проба): ep05_gfx.py demo OUT_DIR
"""
import math, os, random, sys
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ep04_gfx import font, clamp, ease_out, ease_in_out, back_out, glow_layer, _crop_layer, AMIRI  # noqa: E402

W, H = 1920, 1080
NIGHT = (12, 16, 44)
INDIGO = (30, 34, 86)
TEAL = (16, 92, 104)
TEAL_D = (8, 44, 54)
SEA = (6, 28, 40)
CORAL = (240, 110, 86)
AMBER = (255, 182, 84)
AMBER_L = (255, 222, 160)
ROSE = (255, 196, 170)
CREAM = (255, 247, 234)
PARCH = (250, 240, 220)
BROWN = (110, 70, 40)
HORIZON = 700


def lerp(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(len(a)))


# ---------- фон: ночной горизонт, который теплеет ----------

def sky_bg(warm=0.0, w=W, h=H, horizon=HORIZON):
    """Небо над морем. warm 0 — глубокая ночь, 1 — рассвет."""
    im = Image.new('RGB', (w, h))
    d = ImageDraw.Draw(im)
    top0, top1 = NIGHT, (58, 44, 96)
    hor0, hor1 = TEAL, CORAL
    for y in range(horizon):
        k = (y / horizon) ** 1.6
        c = lerp(lerp(top0, top1, warm), lerp(hor0, hor1, warm), k)
        d.line([(0, y), (w, y)], fill=c)
    for y in range(horizon, h):
        k = (y - horizon) / (h - horizon)
        c = lerp(lerp((14, 52, 64), (120, 70, 70), warm * 0.8), SEA, k ** 0.7)
        d.line([(0, y), (w, y)], fill=c)
    im = im.convert('RGBA')
    # звёзды гаснут к рассвету
    rnd = random.Random(5)
    st = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ds = ImageDraw.Draw(st)
    for _ in range(140):
        x, y = rnd.uniform(0, w), rnd.uniform(0, horizon * 0.75)
        r = rnd.uniform(0.8, 2.2); a = int(rnd.uniform(90, 220) * (1 - warm))
        ds.ellipse((x - r, y - r, x + r, y + r), fill=(255, 250, 235, a))
    im.alpha_composite(st)
    return im


def sun(img, cx, cy, r=118, a=1.0, horizon=HORIZON):
    """Солнце с ореолом и дорожкой на воде; часть ниже горизонта не видна."""
    w, h = img.size
    img.alpha_composite(glow_layer(img.size, cx, cy, r * 3.2, color=AMBER_L, strength=0.55 * a))
    img.alpha_composite(glow_layer(img.size, cx, cy, r * 1.7, color=AMBER, strength=0.8 * a))
    lay = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k in range(int(r), 0, -2):
        c = lerp(CORAL, (255, 238, 190), 1 - k / r)
        d.ellipse((cx - k, cy - k, cx + k, cy + k), fill=c + (int(255 * a),))
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rectangle((0, 0, w, horizon), fill=255)
    lay.putalpha(Image.composite(lay.getchannel('A'), Image.new('L', (w, h), 0), m))
    img.alpha_composite(lay)
    # дорожка на воде
    path = Image.new('L', (w, h), 0); dp = ImageDraw.Draw(path)
    for y in range(horizon + 4, h, 7):
        k = (y - horizon) / (h - horizon)
        hw = r * (0.5 + 1.6 * k)
        dp.line([(cx - hw, y), (cx + hw, y)], fill=int(120 * a * (1 - 0.6 * k)), width=3)
    pl = Image.new('RGBA', (w, h), AMBER_L + (0,)); pl.putalpha(path.filter(ImageFilter.GaussianBlur(2)))
    img.alpha_composite(pl)


def lights_row(img, n_lit, pop=1.0, y=968, gap=92, r=13, current=None):
    """Ряд из 5 огоньков: горящие — янтарные с ореолом, остальные — тусклые кольца."""
    w = img.size[0]
    x0 = w / 2 - gap * 2
    for i in range(5):
        x = x0 + gap * i
        if i < n_lit:
            k = 1.0 if (current is None or i != current) else back_out(pop)
            img.alpha_composite(glow_layer(img.size, x, y, 40, color=AMBER, strength=0.85 * (k if i == current else 1)))
    d = ImageDraw.Draw(img)
    for i in range(5):
        x = x0 + gap * i
        if i < n_lit:
            k = 1.0 if (current is None or i != current) else max(0.05, back_out(pop))
            rr = r * k
            d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=AMBER_L + (255,), outline=CORAL + (255,), width=3)
        else:
            d.ellipse((x - r, y - r, x + r, y + r), outline=(200, 210, 230, 150), width=3)


# ---------- перебивка «ISSUE n/5» ----------

def issue_card(n, name, sub_fr, t=0.0, dur=3.5):
    """Тёмный горизонт; солнце встаёт тем выше, чем дальше история; загорается n-й огонёк."""
    rise = ease_out((t - 0.15) / 1.6)
    final_y = HORIZON - 40 - 62 * n          # с каждой историей солнце выше
    cy = HORIZON + 150 + (final_y - HORIZON - 150) * rise
    warm = clamp(0.12 + 0.17 * n * rise)
    img = sky_bg(warm)
    sun(img, 1380, cy, 118, a=clamp(0.3 + rise))
    lights_row(img, n, pop=clamp((t - 1.0) / 0.4), current=n - 1)
    d = ImageDraw.Draw(img)
    a = ease_out((t - 0.2) / 0.45)
    xs = 170 + (1 - a) * 50
    lab = 'ISSUE'
    f1 = font('InterDisplay-Black.otf', 50)
    tw = f1.getlength(lab)
    d.rounded_rectangle((xs, 250, xs + tw + 56, 326), 38, fill=TEAL_D + (int(235 * a),), outline=AMBER + (int(255 * a),), width=4)
    d.text((xs + 28, 288), lab, font=f1, fill=CREAM + (int(255 * a),), anchor='lm')
    s = back_out((t - 0.4) / 0.5)
    if t > 0.4:
        fn = font('InterDisplay-Black.otf', max(8, int(230 * s)))
        d.text((xs - 6, 590), str(n), font=fn, fill=CREAM + (255,), anchor='ls')
        nw = fn.getlength(str(n))
        d.text((xs + nw + 12, 590), '/5', font=font('InterDisplay-Black.otf', max(8, int(104 * s))), fill=AMBER + (255,), anchor='ls')
    b = ease_out((t - 0.75) / 0.5)
    if b > 0:
        d.text((xs, 640), name, font=font('InterDisplay-Black.otf', 104), fill=CREAM + (int(255 * b),), anchor='la')
        if sub_fr:
            d.text((xs + 4, 770), sub_fr, font=font('Inter-SemiBoldItalic.otf', 46), fill=AMBER_L + (int(235 * b),), anchor='la')
    if t < 0.3:
        img = Image.blend(Image.new('RGBA', img.size, (0, 0, 0, 255)), img, ease_out(t / 0.3))
    if t > dur - 0.35:
        img = Image.blend(img, Image.new('RGBA', img.size, AMBER_L + (255,)), ease_in_out((t - (dur - 0.35)) / 0.35))
    return img


def title_card(t, dur=4.0, fr='5 PROPHÈTES · 5 ISSUES', sub='Quand tout semblait perdu…'):
    """Заставка после крючка: ночь, огоньки загораются по одному, на горизонте занимается заря."""
    warm = 0.15 + 0.25 * ease_out(t / dur)
    img = sky_bg(warm)
    sun(img, W / 2, HORIZON + 70 - 60 * ease_out(t / dur), 110, a=0.7)
    n_lit = sum(1 for i in range(5) if t > 0.3 + i * 0.18)
    cur = n_lit - 1 if n_lit else None
    lights_row(img, n_lit, pop=clamp((t - 0.3 - (n_lit - 1) * 0.18) / 0.3) if n_lit else 0, current=cur)
    d = ImageDraw.Draw(img)
    a = ease_out((t - 0.5) / 0.6)
    y = 400 + (1 - a) * 40
    d.text((W / 2, y), fr, font=font('InterDisplay-Black.otf', 112), fill=CREAM + (int(255 * a),), anchor='mm')
    b = ease_out((t - 1.0) / 0.6)
    d.text((W / 2, y + 120), sub, font=font('Inter-SemiBoldItalic.otf', 50), fill=AMBER_L + (int(235 * b),), anchor='mm')
    if t < 0.25:
        img = Image.blend(Image.new('RGBA', img.size, (0, 0, 0, 255)), img, ease_out(t / 0.25))
    if t > dur - 0.35:
        img = Image.blend(img, Image.new('RGBA', img.size, AMBER_L + (255,)), ease_in_out((t - (dur - 0.35)) / 0.35))
    return img


def end_card(t, dur=15.0, bg=None):
    """Конечная заставка: рассвет, название канала, места под элементы конечной заставки YouTube."""
    img = (bg or dawn_end_bg()).copy()
    d = ImageDraw.Draw(img)
    a = ease_out(t / 0.8)
    d.text((W / 2, 150), 'Laisse une trace', font=font('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf', 92),
           fill=CREAM + (int(255 * a),), anchor='mm')
    d.text((W / 2, 240), 'Abonne-toi · Partage · Garde la phrase', font=font('Inter-SemiBold.otf', 44),
           fill=AMBER_L + (int(235 * a),), anchor='mm')
    for x0 in (250, 1010):
        d.rounded_rectangle((x0, 400, x0 + 660, 772), 28, outline=AMBER + (int(210 * a),), width=5)
        d.rounded_rectangle((x0 + 10, 410, x0 + 650, 762), 22, fill=TEAL_D + (int(120 * a),))
    d.text((580, 820), 'Vidéo précédente', font=font('Inter-Bold.otf', 38), fill=CREAM + (int(255 * a),), anchor='mm')
    d.text((1340, 820), 'À voir aussi', font=font('Inter-Bold.otf', 38), fill=CREAM + (int(255 * a),), anchor='mm')
    if t > dur - 0.6:
        img = Image.blend(img, Image.new('RGBA', img.size, (0, 0, 0, 255)), ease_in_out((t - (dur - 0.6)) / 0.6))
    return img


_END_BG = None


def dawn_end_bg():
    global _END_BG
    if _END_BG is None:
        im = sky_bg(0.85)
        sun(im, W / 2, HORIZON - 30, 120, a=1.0)
        lights_row(im, 5, y=968)
        _END_BG = im
    return _END_BG


# ---------- плашки, лента-источник, пергамент, субтитры ----------

def pill(img, text, cx, cy, size=56, a=1.0, maxw=1160):
    f = font('InterDisplay-Black.otf', size)
    while f.getlength(text) > maxw - 140 and size > 34:
        size -= 2; f = font('InterDisplay-Black.otf', size)
    d = ImageDraw.Draw(img)
    tw = f.getlength(text)
    pad, hh = int(size * 0.7), int(size * 1.5)
    bw = tw + pad * 2 + 34
    box = (cx - bw / 2, cy - hh / 2, cx + bw / 2, cy + hh / 2)
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((box[0], box[1] + 8, box[2], box[3] + 8), 18, fill=(0, 0, 0, int(110 * a)))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
    d.rounded_rectangle(box, 18, fill=TEAL_D + (int(228 * a),), outline=AMBER + (int(255 * a),), width=4)
    d.line([(box[0] + 16, box[3] - 8), (box[2] - 16, box[3] - 8)], fill=CORAL + (int(200 * a),), width=3)
    lx = box[0] + pad * 0.55 + 10
    img.alpha_composite(glow_layer(img.size, lx, cy, 22, color=AMBER, strength=0.9 * a))
    d = ImageDraw.Draw(img)
    d.ellipse((lx - 8, cy - 8, lx + 8, cy + 8), fill=AMBER_L + (int(255 * a),))
    d.text((box[0] + pad + 34, cy + 2), text, font=f, fill=CREAM + (int(255 * a),), anchor='lm')
    return box


def _split_src(lines):
    """['CORAN', 'Al-Qamar 54:10'] → заголовок и строки (название мелко, номер крупно)."""
    head = 'HADITH'
    if lines and lines[0].upper() in ('CORAN', 'HADITH'):
        head, lines = lines[0].upper(), lines[1:]
    out = []
    for ln in lines:
        parts = ln.rsplit(' ', 1)
        if len(parts) == 2 and any(ch.isdigit() for ch in parts[1]):
            out += [(parts[0], 'name'), (parts[1], 'num')]
        else:
            out.append((ln, 'note'))
    return head, out


def ribbon_layer(lines, width=290):
    """Лента-закладка: коралловая, с янтарными краями и вырезом-«ласточкиным хвостом» внизу."""
    head, rows = _split_src(lines)
    fh = font('Inter-Bold.otf', 30)
    fonts_ = {'name': font('Inter-SemiBold.otf', 36), 'num': font('InterDisplay-Black.otf', 64), 'note': font('Inter-MediumItalic.otf', 28)}
    items = []
    for txt, kind in rows:
        f = fonts_[kind]
        while f.getlength(txt) > width - 44 and f.size > 18:
            f = font(f.path, f.size - 2)
        items.append((txt, f))
    hgt = 96 + sum(int(f.size * 1.3) for _, f in items) + 90
    S = 2
    lay = Image.new('RGBA', ((width + 40) * S, (hgt + 40) * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    x0, x1 = 20 * S, (20 + width) * S
    notch = 54 * S
    poly = [(x0, 0), (x1, 0), (x1, hgt * S), ((x0 + x1) / 2, hgt * S - notch), (x0, hgt * S)]
    sh = Image.new('RGBA', lay.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).polygon([(x + 10 * S, y + 12 * S) for x, y in poly], fill=(0, 0, 0, 120))
    lay.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10 * S)))
    d = ImageDraw.Draw(lay)
    d.polygon(poly, fill=CORAL + (250,))
    for xx in (x0 + 12 * S, x1 - 12 * S):
        d.line([(xx, 0), (xx, hgt * S - notch * 0.55)], fill=AMBER + (255,), width=4 * S)
    cx = (x0 + x1) / 2
    d.text((cx, 52 * S), head, font=font('Inter-Bold.otf', 30 * S), fill=AMBER_L + (255,), anchor='mm')
    d.line([(cx - 60 * S, 84 * S), (cx + 60 * S, 84 * S)], fill=AMBER_L + (200,), width=2 * S)
    y = 104 * S
    for txt, f in items:
        fs = font(f.path, f.size * S)
        lh = int(f.size * 1.3) * S
        d.text((cx, y + lh / 2), txt, font=fs, fill=CREAM + (255,), anchor='mm'); y += lh
    _ = fh
    return lay.resize((lay.width // S, lay.height // S), Image.LANCZOS)


def parchment_layer(ar, tr, cy=440, w=W, h=H):
    """Арабский текст (голос его не читает) на «пергаменте» с бирюзовой каймой."""
    def draw(img):
        fa = font(AMIRI, 104)
        ft = font('Inter-MediumItalic.otf', 40)
        aw = fa.getlength(ar, direction='rtl', language='ar')
        while aw > w * 0.76:
            fa = font(AMIRI, fa.size - 6); aw = fa.getlength(ar, direction='rtl', language='ar')
        tw = ft.getlength(tr)
        while tw > w * 0.76 and ft.size > 26:
            ft = font(ft.path, ft.size - 2); tw = ft.getlength(tr)
        bw = max(aw, tw) + 170; bh = fa.size * 1.6 + 130
        box = (w / 2 - bw / 2, cy - bh / 2, w / 2 + bw / 2, cy + bh / 2)
        sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle((box[0], box[1] + 16, box[2], box[3] + 16), 24, fill=(0, 0, 0, 130))
        img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
        d = ImageDraw.Draw(img)
        d.rounded_rectangle(box, 24, fill=PARCH + (246,), outline=TEAL + (255,), width=7)
        d.rounded_rectangle((box[0] + 16, box[1] + 16, box[2] - 16, box[3] - 16), 14, outline=AMBER + (200,), width=2)
        for (x, y) in ((box[0] + 16, box[1] + 16), (box[2] - 16, box[1] + 16), (box[0] + 16, box[3] - 16), (box[2] - 16, box[3] - 16)):
            d.regular_polygon((x, y, 11), 4, rotation=45, fill=AMBER + (255,))
        d.text((w / 2, box[1] + 40 + fa.size * 0.62), ar, font=fa, fill=TEAL_D + (255,), anchor='mm', direction='rtl', language='ar')
        d.text((w / 2, box[3] - 56), tr, font=ft, fill=BROWN + (255,), anchor='mm')
    return _crop_layer(draw, w, h)


def caption(img, words, cur, baseline=985, size=56):
    """Субтитр серии 5: белый текст, текущее слово — на янтарной подложке тёмно-бирюзовым."""
    w, h = img.size
    f = font('Inter-ExtraBold.otf', size)
    sp = f.getlength(' ')
    tw = sum(f.getlength(x) for x in words) + sp * (len(words) - 1)
    x = w / 2 - tw / 2
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ds = ImageDraw.Draw(sh)
    xx = x
    for wd in words:
        ds.text((xx, baseline), wd, font=f, fill=(0, 0, 0, 210), anchor='ls', stroke_width=6, stroke_fill=(0, 0, 0, 210))
        xx += f.getlength(wd) + sp
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5)))
    d = ImageDraw.Draw(img)
    for i, wd in enumerate(words):
        ww = f.getlength(wd)
        if i == cur:
            d.rounded_rectangle((x - 9, baseline - size * 0.92, x + ww + 9, baseline + size * 0.24), 12, fill=AMBER + (250,))
            d.text((x, baseline), wd, font=f, fill=TEAL_D, anchor='ls')
        else:
            d.text((x, baseline), wd, font=f, fill=(255, 255, 255), anchor='ls', stroke_width=2, stroke_fill=(10, 20, 30))
        x += ww + sp


def caption_layer(words, cur, baseline=985, size=56):
    return _crop_layer(lambda im: caption(im, words, cur, baseline, size))


def pill_layer(text, cx, cy, size=56):
    return _crop_layer(lambda im: pill(im, text, cx, cy, size))


def plate_layer(text, size=96):
    """Крупная плашка крючка: кремовый текст на тёмно-бирюзовом стекле, янтарная рамка и коралловая черта."""
    f = font('InterDisplay-Black.otf', size)
    lines = text.split('\n')
    tw = max(f.getlength(x) for x in lines)
    while tw > 1000 and size > 50:
        size -= 4; f = font('InterDisplay-Black.otf', size); tw = max(f.getlength(x) for x in lines)
    lh = int(size * 1.14)
    bw = int(tw + 120); bh = int(lh * len(lines) + 84)
    lay = Image.new('RGBA', (bw + 60, bh + 70), (0, 0, 0, 0))
    sh = Image.new('RGBA', lay.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((30, 44, 30 + bw, 44 + bh), 26, fill=(0, 0, 0, 130))
    lay.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle((30, 30, 30 + bw, 30 + bh), 26, fill=TEAL_D + (236,), outline=AMBER + (255,), width=6)
    d.line([(60, 30 + bh - 14), (bw, 30 + bh - 14)], fill=CORAL + (230,), width=5)
    y = 30 + 38
    for ln in lines:
        d.text((30 + bw / 2, y + lh / 2), ln, font=f, fill=CREAM, anchor='mm'); y += lh
    return lay


# ---------- частицы под историю ----------

_SPR = {}


def _sprite(kind):
    if kind not in _SPR:
        if kind == 'mote':
            m = Image.new('L', (24, 24), 0); ImageDraw.Draw(m).ellipse((7, 7, 17, 17), fill=255)
            _SPR[kind] = m.filter(ImageFilter.GaussianBlur(2.4))
        elif kind == 'bubble':
            m = Image.new('L', (28, 28), 0); dd = ImageDraw.Draw(m)
            dd.ellipse((3, 3, 25, 25), outline=230, width=2); dd.ellipse((8, 7, 12, 11), fill=255)
            _SPR[kind] = m.filter(ImageFilter.GaussianBlur(0.6))
        elif kind == 'petal':
            m = Image.new('L', (26, 16), 0); ImageDraw.Draw(m).ellipse((2, 2, 24, 14), fill=235)
            _SPR[kind] = m.filter(ImageFilter.GaussianBlur(1.2))
    return _SPR[kind]


def _blit(img, mask, color, x, y, al, size=None):
    if size:
        mask = mask.resize(size)
    a = mask.point(lambda v: int(v * al))
    spr = Image.new('RGBA', mask.size, color + (0,)); spr.putalpha(a)
    img.alpha_composite(spr, (int(x) - mask.width // 2, int(y) - mask.height // 2))


def particles(img, t, kind='dust', seed_val=7):
    """Лёгкие частицы поверх картинки. kind: dust, embers, petals, rain, spray, bubbles."""
    rnd = random.Random(seed_val * 131 + hash(kind) % 997)
    w, h = img.size
    if kind == 'rain':
        lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for _ in range(110):
            x0, y0 = rnd.uniform(0, w + 300), rnd.uniform(0, h)
            sp = rnd.uniform(900, 1400); ln = rnd.uniform(26, 54)
            y = (y0 + sp * t) % (h + 80) - 40; x = (x0 - 0.25 * sp * t) % (w + 300) - 150
            d.line([(x, y), (x + ln * 0.25, y + ln)], fill=(200, 225, 255, int(rnd.uniform(60, 130))), width=2)
        img.alpha_composite(lay)
        return
    n, spr, col = 22, 'mote', AMBER_L
    if kind == 'embers':
        n, col = 30, (255, 150, 70)
    elif kind == 'petals':
        n, spr, col = 16, 'petal', (255, 240, 245)
    elif kind == 'spray':
        n, col = 26, (225, 245, 255)
    elif kind == 'bubbles':
        n, spr, col = 20, 'bubble', (200, 235, 255)
    m = _sprite(spr)
    for _ in range(n):
        x0, y0 = rnd.uniform(0, w), rnd.uniform(0, h)
        sc = rnd.uniform(0.5, 1.0); ph = rnd.uniform(0, 6.28)
        if kind == 'embers':
            vx, vy = rnd.uniform(-20, 20), rnd.uniform(-90, -40)
            x = (x0 + vx * t + 18 * math.sin(ph + t * 2)) % w; y = (y0 + vy * t) % h
            al = 0.75 * (0.55 + 0.45 * math.sin(ph + t * 7))
        elif kind == 'petals':
            vx, vy = rnd.uniform(10, 40), rnd.uniform(25, 55)
            x = (x0 + vx * t + 30 * math.sin(ph + t * 1.1)) % w; y = (y0 + vy * t) % h
            al = 0.7
        elif kind == 'spray':
            vx, vy = rnd.uniform(60, 140), rnd.uniform(-30, 10)
            x = (x0 + vx * t) % w; y = (y0 + vy * t) % h
            al = 0.5 * (0.5 + 0.5 * math.sin(ph + t * 3))
        elif kind == 'bubbles':
            vx, vy = rnd.uniform(-6, 6), rnd.uniform(-70, -30)
            x = (x0 + vx * t + 10 * math.sin(ph + t * 2.5)) % w; y = (y0 + vy * t) % h
            al = 0.55
        else:
            vx, vy = rnd.uniform(-14, 14), rnd.uniform(-26, -8)
            x = (x0 + vx * t) % w; y = (y0 + vy * t) % h
            al = 0.55 * (0.5 + 0.5 * math.sin(ph + t * 1.3))
        sz = (max(6, int(m.width * sc * (1.3 if kind == 'bubbles' else 1))), max(4, int(m.height * sc * (1.3 if kind == 'bubbles' else 1))))
        _blit(img, m, col, x, y, al, sz)


# ---------- проба ----------

def demo(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    issue_card(1, 'NOUH', '« Je suis vaincu… »', 2.6).convert('RGB').save(os.path.join(out_dir, 'card1.jpg'), quality=88)
    issue_card(4, 'MOUSSA', '« Mon Seigneur est avec moi »', 2.6).convert('RGB').save(os.path.join(out_dir, 'card4.jpg'), quality=88)
    title_card(3.0).convert('RGB').save(os.path.join(out_dir, 'title.jpg'), quality=88)
    end_card(3.0).convert('RGB').save(os.path.join(out_dir, 'end.jpg'), quality=88)
    bg = sky_bg(0.4); sun(bg, 1300, 520, 100)
    pl = plate_layer('UN FEU QUI\nNE BRÛLE PAS')
    bg.alpha_composite(pl, ((W - pl.width) // 2, 70))
    bg.convert('RGB').save(os.path.join(out_dir, 'plate.jpg'), quality=88)
    bg = sky_bg(0.3)
    lay, x, y = pill_layer('« JE SUIS VAINCU »', W / 2, 112); bg.alpha_composite(lay, (x, y))
    lay, x, y = pill_layer("LA MER DEVANT · L'ARMÉE DERRIÈRE", W / 2, 224); bg.alpha_composite(lay, (x, y))
    rb = ribbon_layer(['CORAN', 'Al-Qamar 54:10']); bg.alpha_composite(rb, (1600, 0))
    lay, x, y = parchment_layer('أَنِّي مَغْلُوبٌ فَانْتَصِرْ', 'Annî maghlûbun fa-ntasir'); bg.alpha_composite(lay, (x, y))
    lay, x, y = caption_layer("Je suis vaincu. Accorde-moi la victoire.".split(), 2); bg.alpha_composite(lay, (x, y))
    particles(bg, 1.3, 'embers')
    bg.convert('RGB').save(os.path.join(out_dir, 'overlay.jpg'), quality=88)
    bg = sky_bg(0.3)
    rb = ribbon_layer(['At-Tirmidhi n°3505', 'sahih (al-Albani)']); bg.alpha_composite(rb, (1600, 0))
    rb = ribbon_layer(['Al-Boukhari n°3653', 'Muslim n°2381']); bg.alpha_composite(rb, (1250, 0))
    rb = ribbon_layer(['CORAN', "Al-Anbiyâ' 21:68", "As-Sâffât 37:97"]); bg.alpha_composite(rb, (900, 0))
    particles(bg, 1.3, 'bubbles'); particles(bg, 1.3, 'rain')
    bg.convert('RGB').save(os.path.join(out_dir, 'ribbons.jpg'), quality=88)


if __name__ == '__main__':
    if len(sys.argv) >= 3 and sys.argv[1] == 'demo':
        demo(sys.argv[2])
    else:
        print(__doc__)
