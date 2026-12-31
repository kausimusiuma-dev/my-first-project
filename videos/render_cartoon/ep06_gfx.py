#!/usr/bin/env python3
"""Графика серии 6 «Le Nouvel An : 5 mots» — нарочно другая, чем в сериях 4 и 5.

Серия 5: «из мрака к свету», бирюза, коралл, солнце, 5 огоньков. Серия 6: зимняя ночь —
полночно-синие плашки с серебряной рамкой и золотой чертой, перебивка « PARTIE n/5 » —
снег, серебряные песочные часы, в которых с каждой частью песка вверху меньше, внизу ряд
из 5 листков календаря (текущий загорается золотом). Частица по умолчанию — снег.

Модуль переопределяет цвета и карточки ep05_gfx (рендер ep05 рисует через него).
Всё рисует код (PIL), без затрат. Подписи на экране — только по-французски.
usage (проба): ep06_gfx.py demo OUT_DIR
"""
import math, os, random, sys
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ep05_gfx as G  # noqa: E402
from ep04_gfx import font, clamp, ease_out, ease_in_out, back_out, glow_layer  # noqa: E402

W, H = G.W, G.H
MID = (10, 16, 46)        # полночь
NAVY = (18, 30, 78)
NAVY_D = (12, 20, 52)
SILVER = (206, 218, 238)
FROST = (232, 240, 255)
GOLD = (244, 196, 104)
GOLD_L = (255, 226, 160)
SNOW = (226, 234, 250)
GROUND = 880

# --- палитра плашек, лент, пергамента, субтитров (функции ep05_gfx берут их из модуля) ---
G.TEAL_D = NAVY_D          # фон плашек и цвет арабского текста
G.TEAL = NAVY              # рамка пергамента
G.AMBER = SILVER           # рамки, подложка текущего слова
G.AMBER_L = (26, 36, 86)   # надпись на ленте-закладке и точка плашки (тёмно-синие)
G.CORAL = (214, 160, 60)   # черта под плашкой, лента-закладка (тёмное золото)


def lerp(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(len(a)))


def winter_bg(w=W, h=H, ground=GROUND, glow=0.0):
    im = Image.new('RGB', (w, h)); d = ImageDraw.Draw(im)
    for y in range(ground):
        k = (y / ground) ** 1.5
        d.line([(0, y), (w, y)], fill=lerp(MID, lerp((40, 58, 120), (70, 70, 120), glow), k))
    for y in range(ground, h):
        k = (y - ground) / (h - ground)
        d.line([(0, y), (w, y)], fill=lerp((150, 168, 210), (60, 74, 120), k ** 0.6))
    im = im.convert('RGBA')
    rnd = random.Random(11)
    st = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ds = ImageDraw.Draw(st)
    for _ in range(150):
        x, y = rnd.uniform(0, w), rnd.uniform(0, ground * 0.8)
        r = rnd.uniform(0.8, 2.0)
        ds.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, int(rnd.uniform(80, 210))))
    im.alpha_composite(st)
    return im


def hourglass(img, cx, cy, s=1.0, top=0.5, stream=True, a=1.0):
    """Серебряные песочные часы; top — доля песка в верхней колбе (0..1)."""
    w, h = img.size
    hw, hh, neck = 130 * s, 230 * s, 10 * s
    lay = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    # стекло
    up = [(cx - hw, cy - hh), (cx + hw, cy - hh), (cx + neck, cy), (cx - neck, cy)]
    dn = [(cx - neck, cy), (cx + neck, cy), (cx + hw, cy + hh), (cx - hw, cy + hh)]
    d.polygon(up, fill=(220, 232, 255, int(46 * a))); d.polygon(dn, fill=(220, 232, 255, int(46 * a)))
    # песок вверху: треугольник у горлышка
    if top > 0.01:
        ty = cy - hh * top * 0.92
        k = (cy - ty) / hh
        d.polygon([(cx - neck - (hw - neck) * k, ty), (cx + neck + (hw - neck) * k, ty), (cx + neck, cy - 2), (cx - neck, cy - 2)],
                  fill=GOLD + (int(240 * a),))
    # песок внизу: горка
    bot = 1 - top
    if bot > 0.01:
        by = cy + hh - hh * bot * 0.8
        d.polygon([(cx - hw + 6, cy + hh - 4), (cx + hw - 6, cy + hh - 4), (cx + (hw - 20) * (1 - bot * 0.9), by + 30 * s),
                   (cx, by), (cx - (hw - 20) * (1 - bot * 0.9), by + 30 * s)], fill=GOLD + (int(240 * a),))
    if stream and top > 0.01:
        d.line([(cx, cy), (cx, cy + hh - hh * bot * 0.8)], fill=GOLD_L + (int(230 * a),), width=max(2, int(4 * s)))
    d.line(up[:2] + [], fill=SILVER + (int(255 * a),), width=int(4 * s))
    for poly in (up, dn):
        d.line(poly + [poly[0]], fill=SILVER + (int(230 * a),), width=int(5 * s))
    # рама: крышки и стойки
    for yy in (cy - hh - 18 * s, cy + hh + 18 * s):
        d.rounded_rectangle((cx - hw - 40 * s, yy - 16 * s, cx + hw + 40 * s, yy + 16 * s), int(10 * s), fill=SILVER + (int(255 * a),),
                            outline=(140, 156, 190, int(255 * a)), width=3)
    for xx in (cx - hw - 26 * s, cx + hw + 26 * s):
        d.rounded_rectangle((xx - 7 * s, cy - hh - 4 * s, xx + 7 * s, cy + hh + 4 * s), int(6 * s), fill=SILVER + (int(235 * a),))
    img.alpha_composite(glow_layer(img.size, cx, cy + hh * 0.5, 260 * s, color=GOLD, strength=0.35 * a))
    img.alpha_composite(lay)


def pages_row(img, n_lit, pop=1.0, y=968, gap=100, current=None):
    """Ряд из 5 листков календаря: прошедшие части — серебро, текущая — золото с ореолом."""
    w = img.size[0]
    x0 = w / 2 - gap * 2
    if current is not None:
        img.alpha_composite(glow_layer(img.size, x0 + gap * current, y, 52, color=GOLD, strength=0.8 * max(0.1, pop)))
    d = ImageDraw.Draw(img)
    for i in range(5):
        x = x0 + gap * i
        bw, bh = 30, 38
        if i == current:
            k = max(0.05, back_out(pop)); bw, bh = bw * (0.7 + 0.3 * k), bh * (0.7 + 0.3 * k)
            d.rounded_rectangle((x - bw, y - bh, x + bw, y + bh), 6, fill=GOLD_L + (255,), outline=GOLD + (255,), width=3)
        elif i < n_lit:
            d.rounded_rectangle((x - bw, y - bh, x + bw, y + bh), 6, fill=SILVER + (235,))
        else:
            d.rounded_rectangle((x - bw, y - bh, x + bw, y + bh), 6, outline=(200, 210, 230, 150), width=3)
        d.line([(x - bw + 8, y - bh + 12), (x + bw - 8, y - bh + 12)], fill=(120, 132, 170, 200), width=3)


def snow(img, t, seed_val=3, n=70):
    rnd = random.Random(seed_val * 977 + 13)
    w, h = img.size
    m = G._sprite('mote')
    for _ in range(n):
        x0, y0 = rnd.uniform(0, w), rnd.uniform(0, h)
        sc = rnd.uniform(0.35, 1.0); ph = rnd.uniform(0, 6.28)
        vy = rnd.uniform(30, 70) * (0.5 + sc)
        x = (x0 + 22 * math.sin(ph + t * 0.9)) % w; y = (y0 + vy * t) % h
        G._blit(img, m, SNOW, x, y, 0.75 * sc, (max(5, int(m.width * sc)), max(5, int(m.height * sc))))


def issue_card(n, name, sub_fr, t=0.0, dur=3.5):
    """« PARTIE n/5 »: снег, песочные часы справа (песка вверху всё меньше), листки календаря внизу."""
    img = winter_bg(glow=0.15 * n)
    run = ease_out((t - 0.2) / 2.0)
    top0, top1 = 1 - (n - 1) / 5, 1 - n / 5
    hourglass(img, 1430, 470, 1.0, top=top0 + (top1 - top0) * run, a=clamp(0.3 + t / 0.5))
    snow(img, t + n * 3, seed_val=n)
    pages_row(img, n - 1, pop=clamp((t - 1.0) / 0.4), current=n - 1)
    d = ImageDraw.Draw(img)
    a = ease_out((t - 0.2) / 0.45)
    xs = 170 + (1 - a) * 50
    lab = 'PARTIE'
    f1 = font('InterDisplay-Black.otf', 50)
    tw = f1.getlength(lab)
    d.rounded_rectangle((xs, 250, xs + tw + 56, 326), 38, fill=NAVY_D + (int(235 * a),), outline=SILVER + (int(255 * a),), width=4)
    d.text((xs + 28, 288), lab, font=f1, fill=FROST + (int(255 * a),), anchor='lm')
    s = back_out((t - 0.4) / 0.5)
    if t > 0.4:
        fn = font('InterDisplay-Black.otf', max(8, int(230 * s)))
        d.text((xs - 6, 590), str(n), font=fn, fill=FROST + (255,), anchor='ls')
        nw = fn.getlength(str(n))
        d.text((xs + nw + 12, 590), '/5', font=font('InterDisplay-Black.otf', max(8, int(104 * s))), fill=GOLD + (255,), anchor='ls')
    b = ease_out((t - 0.75) / 0.5)
    if b > 0:
        fsz = 96
        while font('InterDisplay-Black.otf', fsz).getlength(name) > 1080 and fsz > 56:
            fsz -= 4
        d.text((xs, 640), name, font=font('InterDisplay-Black.otf', fsz), fill=FROST + (int(255 * b),), anchor='la')
        if sub_fr:
            d.text((xs + 4, 650 + fsz * 1.2), sub_fr, font=font('Inter-SemiBoldItalic.otf', 46), fill=GOLD_L + (int(235 * b),), anchor='la')
    if t < 0.3:
        img = Image.blend(Image.new('RGBA', img.size, (0, 0, 0, 255)), img, ease_out(t / 0.3))
    if t > dur - 0.35:
        img = Image.blend(img, Image.new('RGBA', img.size, FROST + (255,)), ease_in_out((t - (dur - 0.35)) / 0.35))
    return img


def title_card(t, dur=4.0, fr='NOUVEL AN · 5 MOTS', sub='Un hadith qui change tout'):
    img = winter_bg()
    hourglass(img, W / 2, 560, 0.62, top=0.85 - 0.1 * ease_out(t / dur), a=clamp(t / 0.6))
    snow(img, t, seed_val=1)
    d = ImageDraw.Draw(img)
    a = ease_out((t - 0.5) / 0.6)
    y = 190 + (1 - a) * 40
    d.text((W / 2, y), fr, font=font('InterDisplay-Black.otf', 112), fill=FROST + (int(255 * a),), anchor='mm')
    b = ease_out((t - 1.0) / 0.6)
    d.text((W / 2, y + 112), sub, font=font('Inter-SemiBoldItalic.otf', 50), fill=GOLD_L + (int(235 * b),), anchor='mm')
    if t < 0.25:
        img = Image.blend(Image.new('RGBA', img.size, (0, 0, 0, 255)), img, ease_out(t / 0.25))
    if t > dur - 0.35:
        img = Image.blend(img, Image.new('RGBA', img.size, FROST + (255,)), ease_in_out((t - (dur - 0.35)) / 0.35))
    return img


_END = None


def end_bg():
    global _END
    if _END is None:
        im = winter_bg(glow=0.6)
        hourglass(im, W / 2, 1010, 0.3, top=0.0, stream=False)
        _END = im
    return _END


def end_card(t, dur=15.0, bg=None):
    img = end_bg().copy()
    snow(img, t, seed_val=9, n=50)
    d = ImageDraw.Draw(img)
    a = ease_out(t / 0.8)
    d.text((W / 2, 150), 'Laisse une trace', font=font('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf', 92),
           fill=FROST + (int(255 * a),), anchor='mm')
    d.text((W / 2, 240), 'Abonne-toi · Partage · Écris « 1448 »', font=font('Inter-SemiBold.otf', 44),
           fill=GOLD_L + (int(235 * a),), anchor='mm')
    for x0 in (250, 1010):
        d.rounded_rectangle((x0, 400, x0 + 660, 772), 28, outline=SILVER + (int(210 * a),), width=5)
        d.rounded_rectangle((x0 + 10, 410, x0 + 650, 762), 22, fill=NAVY_D + (int(120 * a),))
    d.text((580, 820), 'Vidéo précédente', font=font('Inter-Bold.otf', 38), fill=FROST + (int(255 * a),), anchor='mm')
    d.text((1340, 820), 'À voir aussi', font=font('Inter-Bold.otf', 38), fill=FROST + (int(255 * a),), anchor='mm')
    if t > dur - 0.6:
        img = Image.blend(img, Image.new('RGBA', img.size, (0, 0, 0, 255)), ease_in_out((t - (dur - 0.6)) / 0.6))
    return img


_orig_particles = G.particles


def particles(img, t, kind='dust', seed_val=7):
    if kind == 'snow':
        return snow(img, t, seed_val=seed_val, n=60)
    keep = G.AMBER_L
    G.AMBER_L = GOLD_L  # пылинки — золотые
    try:
        return _orig_particles(img, t, kind, seed_val)
    finally:
        G.AMBER_L = keep


G.issue_card = issue_card
G.title_card = title_card
G.end_card = end_card
G.particles = particles


def demo(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    issue_card(1, 'CINQ MOTS', '« Il fait partie d\'eux »', 2.6).convert('RGB').save(os.path.join(out_dir, 'card1.jpg'), quality=88)
    issue_card(5, 'TA VRAIE ANNÉE', '« Une année de moins »', 2.6).convert('RGB').save(os.path.join(out_dir, 'card5.jpg'), quality=88)
    title_card(2.5).convert('RGB').save(os.path.join(out_dir, 'title.jpg'), quality=88)
    end_card(2.0).convert('RGB').save(os.path.join(out_dir, 'end.jpg'), quality=88)
    im = Image.open(os.path.join(sys.argv[3])).convert('RGBA').resize((W, H)) if len(sys.argv) > 3 else winter_bg()
    def put(x, pos=(0, 0)):
        if isinstance(x, tuple):
            x, pos = x[0], x[1:]
        im.alpha_composite(x, (int(pos[0]), int(pos[1])))
    put(G.plate_layer('10… 9… 8…'), (480, 120))
    put(G.pill_layer("« MINHOUM » : D'EUX", 760, 420))
    G.caption(im, ['Le', 'Prophète', 'a', 'dit', 'une', 'phrase'], 2)
    put(G.parchment_layer('مَنْ تَشَبَّهَ بِقَوْمٍ فَهُوَ مِنْهُمْ', 'Man tachabbaha bi-qawmin fa-houwa minhoum', cy=640))
    put(G.ribbon_layer(['Abou Dawoud n°4031']), (W - 360, 0))
    im.convert('RGB').save(os.path.join(out_dir, 'overlay.jpg'), quality=88)


if __name__ == '__main__':
    if len(sys.argv) >= 3 and sys.argv[1] == 'demo':
        demo(sys.argv[2])
    else:
        print(__doc__)
