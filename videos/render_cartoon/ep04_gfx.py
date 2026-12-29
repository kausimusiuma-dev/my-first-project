#!/usr/bin/env python3
"""Графика серии 4 «7 petites actions…» — нарочно другая, чем в серии 3.

Серия 3: ночь, тёмные плашки, 6 плиток в перебивках, прямоугольный штамп.
Серия 4: светлый песок + изумруд + золото, перебивка «карточка дела» с весами,
на чашу которых падает золотое зёрнышко, полоска из 7 зёрнышек, круглая печать
с источником, карточка с арабским текстом зикра (голос его не читает).

Всё рисует код (PIL), без затрат. Функции возвращают RGBA-кадр нужного размера
или рисуют поверх готового кадра.

usage (проба оформления): ep04_gfx.py demo OUT_DIR
"""
import math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1920, 1080
INTER = '/usr/share/fonts/opentype/inter/'
AMIRI = '/usr/share/fonts/opentype/fonts-hosny-amiri/Amiri-Bold.ttf'

SAND = (244, 232, 210)
CREAM = (255, 248, 232)
EMERALD = (14, 96, 78)
EMERALD_D = (6, 56, 46)
GOLD = (232, 182, 82)
GOLD_L = (255, 226, 150)
BRASS = (190, 142, 66)
BRASS_D = (120, 84, 34)
INK = (40, 30, 20)

_fonts = {}


def font(name, size):
    k = (name, size)
    if k not in _fonts:
        path = name if name.startswith('/') else INTER + name
        _fonts[k] = ImageFont.truetype(path, size)
    return _fonts[k]


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease_out(x):
    x = clamp(x); return 1 - (1 - x) ** 3


def ease_in_out(x):
    x = clamp(x); return x * x * (3 - 2 * x)


def back_out(x, s=1.7):
    x = clamp(x); x -= 1; return x * x * ((s + 1) * x + s) + 1


# ---------- фон и узор ----------

def star_pattern(w, h, cell=120, color=EMERALD, alpha=18):
    """Еле заметный восьмиконечный узор (хатам) — фон карточек."""
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    r = cell * 0.36
    for gy in range(-1, h // cell + 2):
        for gx in range(-1, w // cell + 2):
            cx, cy = gx * cell + (cell / 2 if gy % 2 else 0), gy * cell
            pts = []
            for k in range(16):
                a = math.pi / 8 * k
                rr = r if k % 2 == 0 else r * 0.62
                pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
            d.polygon(pts, outline=color + (alpha,), width=2)
    return im


def sand_bg(w=W, h=H):
    """Тёплый песочный фон с мягким светом в центре и узором."""
    yy = [i / (h - 1) for i in range(h)]
    bg = Image.new('RGB', (w, h))
    px = bg.load()
    cx, cy = w * 0.5, h * 0.42
    top, bot = (252, 240, 218), (232, 210, 172)
    for y in range(h):
        base = [top[i] + (bot[i] - top[i]) * yy[y] for i in range(3)]
        for x in range(0, w, 4):
            dd = math.hypot((x - cx) / w, (y - cy) / h)
            g = max(0.0, 1 - dd * 1.6) * 18
            c = tuple(int(min(255, base[i] + g)) for i in range(3))
            for k in range(4):
                if x + k < w:
                    px[x + k, y] = c
    bg = bg.convert('RGBA')
    bg.alpha_composite(star_pattern(w, h))
    return bg


# ---------- зёрнышко ----------

def seed(d, cx, cy, r, filled=True, glow=None, ss=1):
    """Золотое зёрнышко-капля. d — ImageDraw на слое с супер-сэмплингом ss."""
    cx, cy, r = cx * ss, cy * ss, r * ss
    pts = []
    for k in range(48):
        a = 2 * math.pi * k / 48
        rr = r * (1 + 0.18 * math.cos(a + math.pi / 2))  # слегка вытянуто вниз
        pts.append((cx + rr * 0.82 * math.cos(a), cy + rr * math.sin(a)))
    if filled:
        d.polygon(pts, fill=GOLD + (255,), outline=BRASS_D + (255,), width=max(1, int(2 * ss)))
        d.ellipse((cx - r * 0.35, cy - r * 0.55, cx - r * 0.05, cy - r * 0.15), fill=GOLD_L + (255,))
    else:
        d.polygon(pts, outline=BRASS + (200,), width=max(1, int(3 * ss)))


def glow_layer(size, cx, cy, r, color=GOLD_L, strength=1.0):
    """Мягкое свечение: размывается только прозрачность, цвет везде один (без серой каймы)."""
    m = Image.new('L', size, 0)
    ImageDraw.Draw(m).ellipse((cx - r, cy - r, cx + r, cy + r), fill=int(170 * clamp(strength)))
    g = Image.new('RGBA', size, color + (0,))
    g.putalpha(m.filter(ImageFilter.GaussianBlur(r * 0.6)))
    return g


# ---------- весы ----------

def draw_scale(img, cx, top, angle, seed_y=None, seed_on_pan=False, ss=2):
    """Латунные весы. angle > 0 — левая чаша ниже. seed_y — падающее зёрнышко над левой чашей."""
    w, h = img.size
    lay = Image.new('RGBA', (w * ss, h * ss), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    S = lambda v: v * ss
    post_h, beam = 470, 300
    # основание и стойка
    d.rounded_rectangle((S(cx - 150), S(top + post_h + 10), S(cx + 150), S(top + post_h + 46)), S(18), fill=BRASS_D + (255,))
    d.polygon([(S(cx - 90), S(top + post_h + 12)), (S(cx + 90), S(top + post_h + 12)), (S(cx + 28), S(top + post_h - 40)), (S(cx - 28), S(top + post_h - 40))], fill=BRASS + (255,))
    d.rectangle((S(cx - 12), S(top + 20), S(cx + 12), S(top + post_h - 30)), fill=BRASS + (255,), outline=BRASS_D + (255,), width=S(2))
    d.ellipse((S(cx - 26), S(top - 6), S(cx + 26), S(top + 46)), fill=GOLD + (255,), outline=BRASS_D + (255,), width=S(3))
    # коромысло
    ca, sa = math.cos(angle), math.sin(angle)
    pv = (cx, top + 20)
    L = (pv[0] - beam * ca, pv[1] + beam * sa)
    R = (pv[0] + beam * ca, pv[1] - beam * sa)
    d.line([(S(L[0]), S(L[1])), (S(R[0]), S(R[1]))], fill=BRASS_D + (255,), width=S(16))
    d.line([(S(L[0]), S(L[1] - 2)), (S(R[0]), S(R[1] - 2))], fill=GOLD + (255,), width=S(9))
    for E in (L, R):
        d.ellipse((S(E[0] - 12), S(E[1] - 12), S(E[0] + 12), S(E[1] + 12)), fill=GOLD + (255,), outline=BRASS_D + (255,), width=S(2))
    pans = []
    for E in (L, R):
        py = E[1] + 230
        for dx in (-110, 0, 110):
            d.line([(S(E[0]), S(E[1])), (S(E[0] + dx), S(py))], fill=BRASS_D + (230,), width=S(3))
        d.chord((S(E[0] - 130), S(py - 40), S(E[0] + 130), S(py + 60)), 0, 180, fill=BRASS + (255,), outline=BRASS_D + (255,), width=S(3))
        d.line([(S(E[0] - 130), S(py + 10)), (S(E[0] + 130), S(py + 10))], fill=GOLD_L + (255,), width=S(4))
        pans.append((E[0], py + 10))
    # зёрнышко
    if seed_on_pan:
        seed(d, pans[0][0], pans[0][1] - 22, 20, ss=ss)
    elif seed_y is not None:
        seed(d, pans[0][0], seed_y, 20, ss=ss)
    lay = lay.resize((w, h), Image.LANCZOS)
    img.alpha_composite(lay)
    return pans


# ---------- полоска из 7 зёрнышек ----------

def seed_bar(img, n_filled, pop=1.0, y=92, ss=2):
    w, h = img.size
    lay = Image.new('RGBA', (w * ss, h * ss), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    gap = 74; x0 = w / 2 - gap * 3
    for i in range(7):
        x = x0 + gap * i
        if i < n_filled - 1 or (i == n_filled - 1 and pop >= 1):
            seed(d, x, y, 17, ss=ss)
        elif i == n_filled - 1:
            seed(d, x, y, 17 * (0.4 + 0.6 * back_out(pop)), ss=ss)
        else:
            seed(d, x, y, 17, filled=False, ss=ss)
    lay = lay.resize((w, h), Image.LANCZOS)
    if n_filled:
        img.alpha_composite(glow_layer(img.size, x0 + gap * (n_filled - 1), y, 46, strength=0.9 * clamp(pop)))
    img.alpha_composite(lay)


# ---------- перебивка «карточка дела» ----------

def action_card(n, title_fr, sub_ru=None, t=0.0, dur=3.5, bg=None):
    """Кадр перебивки «ACTION n/7» на момент t (0..dur)."""
    img = (bg or sand_bg()).copy()
    # падение зёрнышка и качание весов
    fall0, fall1 = 0.55, 1.15
    angle, seed_y, on_pan = 0.0, None, False
    end_y = 330 + 20 + 230 + 10 - 22  # зёрнышко лежит на левой чаше (top=330)
    if t < fall0:
        seed_y = -40
    elif t < fall1:
        k = (t - fall0) / (fall1 - fall0)
        seed_y = -40 + (end_y + 40) * k * k
    else:
        on_pan = True
        tt = t - fall1
        angle = 0.16 * (1 - math.exp(-6 * tt)) + 0.05 * math.exp(-2.5 * tt) * math.sin(14 * tt)
    if t >= fall1 - 0.02:
        flash = clamp(1 - (t - fall1) / 0.6)
        img.alpha_composite(glow_layer(img.size, 560 - 300, 360 + 250, 120, strength=0.8 * flash + 0.25))
    draw_scale(img, 560, 330, angle, seed_y=seed_y, seed_on_pan=on_pan)
    seed_bar(img, n, pop=clamp((t - fall1) / 0.35))
    # текст справа
    d = ImageDraw.Draw(img)
    a = ease_out((t - 0.15) / 0.45)
    xs = 1010 + (1 - a) * 60
    lab = 'ACTION'
    f1 = font('InterDisplay-Black.otf', 54)
    tw = f1.getlength(lab)
    d.rounded_rectangle((xs, 236, xs + tw + 56, 316), 40, fill=EMERALD + (int(255 * a),), outline=GOLD + (int(255 * a),), width=4)
    d.text((xs + 28, 276), lab, font=f1, fill=CREAM + (int(255 * a),), anchor='lm')
    s = back_out((t - 0.35) / 0.5)
    if t > 0.35:
        fn = font('InterDisplay-Black.otf', max(8, int(250 * s)))
        d.text((xs - 6, 610), str(n), font=fn, fill=EMERALD_D + (255,), anchor='ls')
        nw = fn.getlength(str(n))
        d.text((xs + nw + 10, 610), '/7', font=font('InterDisplay-Black.otf', max(8, int(110 * s))), fill=BRASS + (255,), anchor='ls')
    b = ease_out((t - 0.7) / 0.5)
    if b > 0:
        ft = font('InterDisplay-Black.otf', 72)
        y = 670
        for line in title_fr.split('\n'):
            d.text((xs, y), line, font=ft, fill=EMERALD + (int(255 * b),), anchor='la'); y += 86
        if sub_ru:
            d.text((xs, y + 14), sub_ru, font=font('Inter-SemiBold.otf', 38), fill=BRASS_D + (int(220 * b),), anchor='la')
    # вход и выход: золотая вспышка
    if t < 0.25:
        img = Image.blend(Image.new('RGBA', img.size, GOLD_L + (255,)), img, ease_out(t / 0.25))
    if t > dur - 0.35:
        img = Image.blend(img, Image.new('RGBA', img.size, (255, 244, 220, 255)), ease_in_out((t - (dur - 0.35)) / 0.35))
    return img


# ---------- плашки, печать, карточка зикра, субтитры ----------

def pill(img, text, cx, cy, size=54, a=1.0, center=True):
    d = ImageDraw.Draw(img)
    f = font('InterDisplay-Black.otf', size)
    tw = f.getlength(text)
    pad, hh = int(size * 0.75), int(size * 1.5)
    x0 = cx - (tw + pad * 2 + 30) / 2 if center else cx
    box = (x0, cy - hh / 2, x0 + tw + pad * 2 + 30, cy + hh / 2)
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((box[0] + 4, box[1] + 8, box[2] + 4, box[3] + 8), hh // 2, fill=(0, 0, 0, int(90 * a)))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    d.rounded_rectangle(box, hh // 2, fill=EMERALD + (int(240 * a),), outline=GOLD + (int(255 * a),), width=4)
    dd = ImageDraw.Draw(img)
    seed(dd, box[0] + pad * 0.75 + 6, cy, size * 0.2)
    d.text((box[0] + pad + 30, cy + 2), text, font=f, fill=CREAM + (int(255 * a),), anchor='lm')
    return box


def medallion(img, lines, cx, cy, r=170, t=1.0):
    """Круглая печать с источником; t 0..1 — «пришлёпывание»."""
    s = 1.6 - 0.6 * back_out(t, 2.2) if t < 1 else 1.0
    a = clamp(t * 3)
    R = int(r * s); size = R * 2 + 40
    lay = Image.new('RGBA', (size * 2, size * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    c = size
    d.ellipse((c - 2 * R, c - 2 * R, c + 2 * R, c + 2 * R), fill=CREAM + (250,), outline=EMERALD + (255,), width=14)
    d.ellipse((c - 2 * R + 26, c - 2 * R + 26, c + 2 * R - 26, c + 2 * R - 26), outline=GOLD + (255,), width=6)
    for k in range(36):
        aa = 2 * math.pi * k / 36
        x, y = c + (2 * R - 13) * math.cos(aa), c + (2 * R - 13) * math.sin(aa)
        d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=GOLD + (255,))
    head = 'SOURCE'
    if lines and lines[0].upper() in ('CORAN', 'HADITH', 'HADITH QUDSI'):
        head, lines = lines[0].upper(), lines[1:]
    fs = int(R * 0.30)
    d.text((c, c - 2 * R * 0.56), head, font=font('Inter-Bold.otf', int(fs * 1.1)), fill=BRASS_D + (255,), anchor='mm')
    n = len(lines)
    big = font('InterDisplay-Black.otf', int(fs * 2.1))
    small = font('Inter-SemiBold.otf', int(fs * 1.45))
    fonts_ = [big if (k == 0 or ('n°' in ln)) else small for k, ln in enumerate(lines)]
    fitted = []
    for ln, ff in zip(lines, fonts_):
        while ff.getlength(ln) > 2 * R * 1.5 and ff.size > 20:
            ff = font(ff.path, ff.size - 4)
        fitted.append(ff)
    hs = [ff.size * 1.18 for ff in fitted]
    y = c + 2 * R * 0.08 - sum(hs) / 2
    for ln, ff, hh in zip(lines, fitted, hs):
        d.text((c, y + hh / 2), ln, font=ff, fill=EMERALD_D + (255,), anchor='mm'); y += hh
    lay = lay.resize((size, size), Image.LANCZOS).rotate(-8, resample=Image.BICUBIC)
    if a < 1:
        al = lay.getchannel('A').point(lambda v: int(v * a)); lay.putalpha(al)
    img.alpha_composite(lay, (int(cx - size / 2), int(cy - size / 2)))


def dhikr_card(img, ar, tr, cy=440, a=1.0):
    """Карточка с арабским текстом зикра и транскрипцией. Голос текст не читает."""
    w, h = img.size
    fa = font(AMIRI, 104)
    ft = font('Inter-MediumItalic.otf', 40)
    aw = fa.getlength(ar, direction='rtl', language='ar')
    while aw > w * 0.78:
        fa = font(AMIRI, fa.size - 6); aw = fa.getlength(ar, direction='rtl', language='ar')
    tw = ft.getlength(tr)
    bw = max(aw, tw) + 160; bh = fa.size * 1.6 + 130
    box = (w / 2 - bw / 2, cy - bh / 2, w / 2 + bw / 2, cy + bh / 2)
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((box[0], box[1] + 14, box[2], box[3] + 14), 46, fill=(0, 0, 0, int(110 * a)))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle(box, 46, fill=EMERALD_D + (232,), outline=GOLD + (255,), width=5)
    d.rounded_rectangle((box[0] + 16, box[1] + 16, box[2] - 16, box[3] - 16), 34, outline=GOLD + (120,), width=2)
    d.text((w / 2, box[1] + 40 + fa.size * 0.62), ar, font=fa, fill=GOLD_L + (255,), anchor='mm', direction='rtl', language='ar')
    d.text((w / 2, box[3] - 56), tr, font=ft, fill=CREAM + (235,), anchor='mm')
    if a < 1:
        lay.putalpha(lay.getchannel('A').point(lambda v: int(v * a)))
    img.alpha_composite(lay)


def caption(img, words, cur, baseline=985, size=56):
    """Субтитр серии 4: кремовый текст, текущее слово — на изумрудной подложке."""
    w, h = img.size
    f = font('Inter-ExtraBold.otf', size)
    sp = f.getlength(' ')
    tw = sum(f.getlength(x) for x in words) + sp * (len(words) - 1)
    x = w / 2 - tw / 2
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ds = ImageDraw.Draw(sh)
    xx = x
    for wd in words:
        ds.text((xx, baseline), wd, font=f, fill=(0, 0, 0, 200), anchor='ls', stroke_width=6, stroke_fill=(0, 0, 0, 200))
        xx += f.getlength(wd) + sp
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5)))
    d = ImageDraw.Draw(img)
    for i, wd in enumerate(words):
        ww = f.getlength(wd)
        if i == cur:
            d.rounded_rectangle((x - 8, baseline - size * 0.92, x + ww + 8, baseline + size * 0.24), 14, fill=EMERALD + (245,), outline=GOLD + (255,), width=3)
        d.text((x, baseline), wd, font=f, fill=CREAM, anchor='ls', stroke_width=2 if i != cur else 0, stroke_fill=INK)
        x += ww + sp


def light_motes(img, t, n=26, seed_val=7):
    """Медленные светящиеся пылинки поверх картинки (оживляют неподвижный кадр)."""
    import random
    rnd = random.Random(seed_val)
    w, h = img.size
    m = Image.new('L', img.size, 0)
    d = ImageDraw.Draw(m)
    for _ in range(n):
        x0, y0 = rnd.uniform(0, w), rnd.uniform(0, h)
        vx, vy = rnd.uniform(-14, 14), rnd.uniform(-26, -8)
        r = rnd.uniform(2.5, 6)
        ph = rnd.uniform(0, 6.28)
        x = (x0 + vx * t) % w; y = (y0 + vy * t) % h
        al = int(150 * (0.5 + 0.5 * math.sin(ph + t * 1.3)))
        d.ellipse((x - r, y - r, x + r, y + r), fill=al)
    lay = Image.new('RGBA', img.size, GOLD_L + (0,))
    lay.putalpha(m.filter(ImageFilter.GaussianBlur(1.6)))
    img.alpha_composite(lay)



# ---------- готовые слои для сборки (рисуются один раз и кэшируются) ----------

def _crop_layer(draw_fn, w=W, h=H):
    """Рисует на прозрачном кадре и возвращает (слой, x, y) по границам нарисованного."""
    lay = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    draw_fn(lay)
    bb = lay.getchannel('A').getbbox() or (0, 0, 1, 1)
    return lay.crop(bb), bb[0], bb[1]


def pill_layer(text, cx, cy, size=58):
    return _crop_layer(lambda im: pill(im, text, cx, cy, size))


def medallion_layer(lines, r=118):
    lay, x, y = _crop_layer(lambda im: medallion(im, lines, W / 2, H / 2, r=r, t=1.0))
    return lay


def dhikr_layer(ar, tr, cy=440):
    return _crop_layer(lambda im: dhikr_card(im, ar, tr, cy=cy))


def caption_layer(words, cur, baseline=985, size=56):
    return _crop_layer(lambda im: caption(im, words, cur, baseline, size))


_MOTE = None


def motes_fast(img, t, n=22, seed_val=7):
    """Дешёвые светящиеся пылинки: готовый мягкий спрайт вместо размытия всего кадра."""
    global _MOTE
    import random
    if _MOTE is None:
        m = Image.new('L', (24, 24), 0)
        ImageDraw.Draw(m).ellipse((7, 7, 17, 17), fill=255)
        m = m.filter(ImageFilter.GaussianBlur(2.4))
        _MOTE = m
    rnd = random.Random(seed_val)
    w, h = img.size
    for _ in range(n):
        x0, y0 = rnd.uniform(0, w), rnd.uniform(0, h)
        vx, vy = rnd.uniform(-14, 14), rnd.uniform(-26, -8)
        sc = rnd.uniform(0.5, 1.0); ph = rnd.uniform(0, 6.28)
        x = (x0 + vx * t) % w; y = (y0 + vy * t) % h
        al = 0.55 * (0.5 + 0.5 * math.sin(ph + t * 1.3))
        sz = max(6, int(24 * sc))
        a = _MOTE.resize((sz, sz)).point(lambda v: int(v * al))
        spr = Image.new('RGBA', (sz, sz), GOLD_L + (0,)); spr.putalpha(a)
        img.alpha_composite(spr, (int(x) - sz // 2, int(y) - sz // 2))


def plate_layer(text, size=86, sub=None):
    """Крупная плашка крючка: кремовый текст на изумруде с золотой рамкой, 2–3 строки."""
    f = font('InterDisplay-Black.otf', size)
    lines = text.split('\n')
    tw = max(f.getlength(x) for x in lines)
    while tw > 900 and size > 50:
        size -= 4; f = font('InterDisplay-Black.otf', size); tw = max(f.getlength(x) for x in lines)
    lh = int(size * 1.16)
    fs = font('Inter-SemiBold.otf', 40) if sub else None
    bw = int(tw + 110); bh = int(lh * len(lines) + 80 + (60 if sub else 0))
    lay = Image.new('RGBA', (bw + 60, bh + 70), (0, 0, 0, 0))
    sh = Image.new('RGBA', lay.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((30, 44, 30 + bw, 44 + bh), 44, fill=(0, 0, 0, 120))
    lay.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle((30, 30, 30 + bw, 30 + bh), 44, fill=EMERALD_D + (238,), outline=GOLD + (255,), width=6)
    d.rounded_rectangle((46, 46, 14 + bw, 14 + bh), 32, outline=GOLD + (110,), width=2)
    y = 30 + 40
    for ln in lines:
        d.text((30 + bw / 2, y + lh / 2), ln, font=f, fill=CREAM, anchor='mm'); y += lh
    if sub:
        d.text((30 + bw / 2, y + 30), sub, font=fs, fill=GOLD_L, anchor='mm')
    return lay


def title_card(t, dur=4.0, bg=None, fr='7 PETITES ACTIONS\nQUI PÈSENT DES MONTAGNES', ru='7 маленьких дел, которые весят как горы'):
    """Заставка после крючка: полоска из 7 пустых зёрнышек, название поднимается."""
    img = (bg or sand_bg()).copy()
    d = ImageDraw.Draw(img)
    # зёрнышки появляются по одному
    ss = 2
    lay = Image.new('RGBA', (W * ss, H * ss), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    gap = 84; x0 = W / 2 - gap * 3
    for i in range(7):
        k = back_out((t - 0.2 - i * 0.12) / 0.35)
        if t > 0.2 + i * 0.12:
            seed(dl, x0 + gap * i, 300, 20 * max(0.05, k), ss=ss)
    img.alpha_composite(lay.resize((W, H), Image.LANCZOS))
    a = ease_out((t - 0.5) / 0.6)
    f = font('InterDisplay-Black.otf', 104)
    y = 470 + (1 - a) * 40
    for line in fr.split('\n'):
        d.text((W / 2, y), line, font=f, fill=EMERALD_D + (int(255 * a),), anchor='mm'); y += 124
    b = ease_out((t - 1.0) / 0.6)
    d.text((W / 2, y + 24), ru, font=font('Inter-SemiBold.otf', 42), fill=BRASS_D + (int(230 * b),), anchor='mm')
    if t < 0.25:
        img = Image.blend(Image.new('RGBA', img.size, GOLD_L + (255,)), img, ease_out(t / 0.25))
    if t > dur - 0.35:
        img = Image.blend(img, Image.new('RGBA', img.size, (255, 244, 220, 255)), ease_in_out((t - (dur - 0.35)) / 0.35))
    return img


def end_card(t, dur=15.0, bg=None):
    """Конечная заставка: название канала, «Abonne-toi», места под элементы конечной заставки YouTube."""
    img = (bg or sand_bg()).copy()
    d = ImageDraw.Draw(img)
    a = ease_out(t / 0.8)
    d.text((W / 2, 150), 'Laisse une trace', font=font('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf', 92),
           fill=EMERALD_D + (int(255 * a),), anchor='mm')
    d.text((W / 2, 240), 'Abonne-toi · Partage · Relève le défi', font=font('Inter-SemiBold.otf', 44),
           fill=BRASS_D + (int(230 * a),), anchor='mm')
    # две рамки под видео (YouTube ставит туда свои элементы)
    for x0 in (250, 1010):
        d.rounded_rectangle((x0, 400, x0 + 660, 400 + 372), 28, outline=GOLD + (int(200 * a),), width=5)
        d.rounded_rectangle((x0 + 10, 410, x0 + 650, 762), 22, fill=EMERALD + (int(40 * a),))
    d.text((580, 820), 'Vidéo précédente', font=font('Inter-Bold.otf', 38), fill=EMERALD + (int(255 * a),), anchor='mm')
    d.text((1340, 820), 'À voir aussi', font=font('Inter-Bold.otf', 38), fill=EMERALD + (int(255 * a),), anchor='mm')
    seed_bar(img, 7, pop=1.0, y=960)
    if t > dur - 0.6:
        img = Image.blend(img, Image.new('RGBA', img.size, (0, 0, 0, 255)), ease_in_out((t - (dur - 0.6)) / 0.6))
    return img

# ---------- проба оформления ----------

def dawn_placeholder(w=W, h=H):
    """Заглушка вместо картинки Lumean: рассветное небо и холмы (только для пробы)."""
    im = Image.new('RGB', (w, h))
    d = ImageDraw.Draw(im)
    for y in range(h):
        k = y / h
        c = (int(250 - 40 * k), int(206 - 30 * k), int(150 + 10 * k)) if k < 0.62 else (int(120 - 40 * k), int(110 - 30 * k), int(80 - 20 * k))
        d.line([(0, y), (w, y)], fill=c)
    im = im.convert('RGBA')
    im.alpha_composite(glow_layer(im.size, w * 0.62, h * 0.58, 260, color=(255, 236, 180), strength=1.0))
    d = ImageDraw.Draw(im)
    pts = [(0, h)] + [(x, h * 0.64 - 70 * math.sin(x / 260) - 40 * math.sin(x / 97)) for x in range(0, w + 1, 20)] + [(w, h)]
    d.polygon(pts, fill=(150, 104, 70, 255))
    pts = [(0, h)] + [(x, h * 0.74 - 40 * math.sin(x / 180 + 1)) for x in range(0, w + 1, 20)] + [(w, h)]
    d.polygon(pts, fill=(112, 76, 50, 255))
    return im


def demo(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    fps = 30
    bg = sand_bg()
    scene = dawn_placeholder()
    words = "Deux paroles légères sur la langue, lourdes dans la balance".split()
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(fps), '-i', '-',
           '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', os.path.join(out_dir, 'ep4_oformlenie_proba.mp4')]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    card_d, sc_d = 3.5, 6.0
    stills = {}
    for i in range(int((card_d + sc_d) * fps)):
        t = i / fps
        if t < card_d:
            fr = action_card(1, 'DEUX PAROLES\nLÉGÈRES ET LOURDES', 'Два слова: лёгкие и тяжёлые', t, card_d, bg)
            if abs(t - 2.4) < 1e-6 or (i == int(2.4 * fps)):
                stills['card'] = fr.copy()
        else:
            u = t - card_d
            z = 1.0 + 0.04 * u / sc_d
            fr = scene.resize((int(W * z), int(H * z)), Image.BILINEAR)
            ox = int((fr.width - W) * (0.2 + 0.6 * u / sc_d))
            fr = fr.crop((ox, (fr.height - H) // 2, ox + W, (fr.height - H) // 2 + H))
            light_motes(fr, u)
            pill(fr, 'ACTION 1/7', W / 2, 120, 50, a=ease_out(u / 0.4))
            if u > 0.6:
                dhikr_card(fr, 'سُبْحَانَ اللَّهِ وَبِحَمْدِهِ، سُبْحَانَ اللَّهِ الْعَظِيمِ', "Subhâna-llâhi wa bi-hamdihi, subhâna-llâhi-l-'azîm", cy=470, a=ease_out((u - 0.6) / 0.5))
            if u > 2.2:
                medallion(fr, ['Al-Boukhari n°6406', 'Muslim n°2694'], 1660, 760, r=118, t=clamp((u - 2.2) / 0.45))
            cur = min(len(words) - 1, int(u / 0.42))
            caption(fr, words, cur)
            if abs(u - 4.0) < 0.5 / fps:
                stills['scene'] = fr.copy()
        p.stdin.write(fr.convert('RGB').tobytes())
    p.stdin.close(); p.wait()
    for k, im in stills.items():
        im.convert('RGB').save(os.path.join(out_dir, f'ep4_oformlenie_{k}.jpg'), quality=90)


if __name__ == '__main__':
    if len(sys.argv) >= 3 and sys.argv[1] == 'demo':
        demo(sys.argv[2])
    else:
        print(__doc__)
