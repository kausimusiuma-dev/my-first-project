#!/usr/bin/env python3
"""Сборщик «мультяшного» стиля: готовые ИИ-клипы + плашки со словами + субтитры.

Клипы (по 5 с) растягиваются под озвучку через карту времени `map`
(пары [время ролика, время клипа]); медленные места сглаживаются смешением
соседних кадров. Поверх — медленный наезд камеры, переходы 0,5 с,
плашки-ключевые слова сверху (как в референсе), штамп источника и
пословные субтитры снизу с золотым текущим словом.

usage:
  cartoon.py SPEC FRAMES_DIR WORDS OUT.mp4 [--workers 4]
  cartoon.py SPEC FRAMES_DIR WORDS OUTDIR --stills 1.0,6.5,...
FRAMES_DIR содержит папки клипов (v1/0001.jpg ...), WORDS — [[слово, начало, конец], ...].
"""
import argparse, json, math, os, subprocess, sys
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont, ImageFilter

INTER = '/usr/share/fonts/opentype/inter/'
AMIRI = '/usr/share/fonts/opentype/fonts-hosny-amiri/Amiri-Bold.ttf'
SAW = 'ﷺ'
COLORS = {'w': (255, 255, 255), 'g': (255, 207, 86), 'r': (255, 96, 84)}

G = {}  # per-process state


def lerp_map(m, t):
    if t <= m[0][0]:
        return m[0][1]
    for (a, sa), (b, sb) in zip(m, m[1:]):
        if t <= b:
            return sa + (sb - sa) * (t - a) / (b - a)
    return m[-1][1]


def clamp(x, a, b):
    return a if x < a else b if x > b else x


def smooth(u):
    u = clamp(u, 0.0, 1.0)
    return u * u * (3 - 2 * u)


def back(u, s=1.7):
    u = clamp(u, 0.0, 1.0) - 1
    return 1 + u * u * ((s + 1) * u + s)


# ---------- кадры клипов ----------
def load(d, i):
    key = (d, i)
    c = G['cache']
    if key not in c:
        if len(c) > 10:
            c.pop(next(iter(c)))
        c[key] = Image.open(os.path.join(G['frames'], d, '%04d.jpg' % (i + 1))).convert('RGB')
    return c[key]


def load_still(path):
    c = G['cache']
    key = ('img', path)
    if key not in c:
        if len(c) > 10:
            c.pop(next(iter(c)))
        im = Image.open(path if os.path.isabs(path) else os.path.join(G['frames'], path)).convert('RGB')
        iw, ih = im.size; r = G['W'] / G['H']
        if abs(iw / ih - r) > 0.01:  # обрезаем по центру до 16:9
            if iw / ih > r:
                nw = int(ih * r); im = im.crop(((iw - nw) // 2, 0, (iw - nw) // 2 + nw, ih))
            else:
                nh = int(iw / r); im = im.crop((0, (ih - nh) // 2, iw, (ih - nh) // 2 + nh))
        c[key] = im
    return c[key]


def shot_frame(k, t):
    sp, W, H = G['spec'], G['W'], G['H']
    s = sp['shots'][k]
    if 'img' in s:  # неподвижная картинка: оживляем плавным движением камеры
        img = load_still(s['img'])
    else:
        fps = sp.get('src_fps', 30)
        n = G['nframes'][s['dir']]
        fi = clamp(lerp_map(s['map'], t) * fps, 0, n - 1)
        i0 = int(math.floor(fi)); fr = fi - i0; i1 = min(i0 + 1, n - 1)
        img = load(s['dir'], i0)
        if fr > 0.03 and i1 != i0:
            img = Image.blend(img, load(s['dir'], i1), fr)
    a, b = G['spans'][k]
    u = clamp((t - a) / max(b - a, 1e-6), 0, 1)
    if 'img' in s:
        u = smooth(u) * 0.6 + u * 0.4
    z0, z1 = s.get('zoom', [1.0, 1.08] if 'img' in s else [1.0, 1.0])
    z = z0 + (z1 - z0) * u
    f = s.get('focus', [0.5, 0.5])
    if isinstance(f[0], list):
        fx = f[0][0] + (f[1][0] - f[0][0]) * u; fy = f[0][1] + (f[1][1] - f[0][1]) * u
    else:
        fx, fy = f
    iw, ih = img.size
    w, h = iw / z, ih / z
    x0 = clamp(fx * iw - w / 2, 0, iw - w); y0 = clamp(fy * ih - h / 2, 0, ih - h)
    if abs(z - 1) < 1e-4 and (iw, ih) == (W, H):
        return img
    return img.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + w, y0 + h))


def background(t):
    sp = G['spec']; xf = sp.get('xfade', 0.5)
    shots = sp['shots']
    k = len(shots) - 1
    for i, s in enumerate(shots):
        if t < s['cut'][1]:
            k = i
            break
    a, b = shots[k]['cut']
    cur = shot_frame(k, t)
    # переход 0,5 с с центром на стыке: из предыдущей сцены или в следующую
    if k > 0 and t < a + xf / 2:
        return Image.blend(shot_frame(k - 1, t), cur, smooth((t - (a - xf / 2)) / xf))
    if k + 1 < len(shots) and t > b - xf / 2:
        return Image.blend(cur, shot_frame(k + 1, t), smooth((t - (b - xf / 2)) / xf))
    return cur


# ---------- плашки ----------
def font(name, size):
    key = (name, size)
    if key not in G['fonts']:
        G['fonts'][key] = ImageFont.truetype(name, size)
    return G['fonts'][key]


def make_pill(text, style, size):
    f = font(INTER + 'InterDisplay-Black.otf', size)
    fa = font(AMIRI, int(size * 1.5))
    parts = []
    for i, seg in enumerate(text.split(SAW)):
        if i:
            parts.append((SAW, fa))
        if seg:
            parts.append((seg, f))
    tw = sum(ff.getlength(s) + (size * 0.16 if s == SAW else 0) for s, ff in parts)
    cap = -f.getbbox('H', anchor='ls')[1]
    px, py = size * 0.62, size * 0.42
    w, h = int(tw + 2 * px), int(cap + 2 * py)
    pad = 24
    img = Image.new('RGBA', (w + 2 * pad, h + 2 * pad + 8), (0, 0, 0, 0))
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((pad, pad + 8, pad + w, pad + h + 8), radius=h // 2, fill=(0, 0, 0, 120))
    img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(img)
    edge = {'w': (232, 186, 82, 235), 'g': (255, 207, 86, 255), 'r': (255, 96, 84, 255)}[style]
    d.rounded_rectangle((pad, pad, pad + w, pad + h), radius=h // 2, fill=(14, 16, 30, 226), outline=edge, width=3)
    x = pad + px; base = pad + py + cap
    for s, ff in parts:
        if s == SAW:
            d.text((x + size * 0.08, base + size * 0.22), s, font=ff, fill=COLORS[style], anchor='ls')
        else:
            d.text((x, base), s, font=ff, fill=COLORS[style], anchor='ls')
        x += ff.getlength(s) + (size * 0.16 if s == SAW else 0)
    return img, pad


def pill_layout():
    """Считает позиции плашек (x может быть 'after' — сразу за предыдущей)."""
    out = []; prev = None
    for p in G['spec'].get('pills', []):
        img, pad = make_pill(p['text'], p.get('style', 'w'), p.get('size', 56))
        w = img.size[0] - 2 * pad
        y = p.get('y', 56)
        if p.get('x') == 'after':
            left = prev['left'] + prev['w'] + p.get('gap', 22)
        else:
            x = p.get('x', 960); a = p.get('anchor', 'C')
            left = x if a == 'L' else x - w if a == 'R' else x - w / 2
        item = dict(p, img=img, pad=pad, w=w, left=left, top=y)
        out.append(item); prev = item
    return out


def alpha_mul(img, k):
    if k >= 0.999:
        return img
    im = img.copy()
    im.putalpha(im.getchannel('A').point(lambda v: int(v * k)))
    return im


def draw_pills(canvas, t):
    for p in G['pills']:
        t0, t1 = p['t']
        if t < t0 or t > t1:
            continue
        u = (t - t0) / 0.26
        s = 0.8 + 0.2 * back(u)
        k = smooth(u / 0.55) * (1 - smooth((t - (t1 - 0.2)) / 0.2))
        img = p['img']
        if abs(s - 1) > 1e-3:
            img = img.resize((max(1, int(img.size[0] * s)), max(1, int(img.size[1] * s))), Image.BICUBIC)
        img = alpha_mul(img, k)
        cx = p['left'] + p['w'] / 2; cy = p['top'] + (p['img'].size[1] - 2 * p['pad'] - 8) / 2
        canvas.alpha_composite(img, (int(cx - img.size[0] / 2), int(cy - img.size[1] / 2 + 4 * s)))


# ---------- штамп источника ----------
def make_stamp(st):
    red = (186, 26, 30)
    l1 = font(INTER + 'InterDisplay-Black.otf', 38); l2 = font(INTER + 'InterDisplay-Black.otf', 62)
    l3 = font(INTER + 'Inter-Bold.otf', 26)
    lines = [(st['line1'], l1), (st['line2'], l2), (st.get('line3', ''), l3)]
    w = int(max(ff.getlength(s) for s, ff in lines) + 90)
    h = 250
    img = Image.new('RGBA', (w + 40, h + 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((20, 20, 20 + w, 20 + h), radius=22, fill=(252, 243, 220, 236), outline=red, width=7)
    d.rounded_rectangle((34, 34, 6 + w, 6 + h), radius=14, outline=red, width=2)
    y = 20 + 62
    for (s, ff), dy in zip(lines, (0, 84, 64)):
        y += dy
        d.text((20 + w / 2, y), s, font=ff, fill=red, anchor='ms')
    # «чернила»: лёгкая неровность прозрачности
    import random
    rnd = random.Random(7)
    a = img.getchannel('A'); px = a.load()
    for _ in range(int(img.size[0] * img.size[1] * 0.05)):
        x = rnd.randrange(img.size[0]); yy = rnd.randrange(img.size[1])
        px[x, yy] = int(px[x, yy] * 0.55)
    img.putalpha(a)
    return img.rotate(st.get('angle', -7), resample=Image.BICUBIC, expand=True)


def draw_stamp(canvas, t):
    sp = G['spec']
    items = ([(sp['stamp'], G['stamp'])] if sp.get('stamp') else []) + list(zip(sp.get('stamps', []), G['stamps']))
    for st, img in items:
        if st['t'][0] <= t <= st['t'][1]:
            draw_one_stamp(canvas, t, st, img)


def draw_one_stamp(canvas, t, st, img):
    t0, t1 = st['t']
    u = (t - t0) / 0.17
    s = 1.0 + 0.8 * (1 - smooth(u)) if u < 1 else 1.0
    k = smooth(u / 0.5) * (1 - smooth((t - (t1 - 0.25)) / 0.25))
    if s != 1.0:
        img = img.resize((int(img.size[0] * s), int(img.size[1] * s)), Image.BICUBIC)
    img = alpha_mul(img, k)
    cx, cy = st['center']
    canvas.alpha_composite(img, (int(cx - img.size[0] / 2), int(cy - img.size[1] / 2)))


# ---------- накладки: плитки ошибок, карточка, затемнение ----------
def tile_img(n, state, size=150):
    """Плитка с номером: state 'g' — золотая, 'r' — красная с трещиной."""
    key = ('tile', n, state, size)
    if key in G['capcache']:
        return G['capcache'][key]
    pad = 26
    img = Image.new('RGBA', (size + 2 * pad, size + 2 * pad + 10), (0, 0, 0, 0))
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((pad, pad + 10, pad + size, pad + size + 10), radius=28, fill=(0, 0, 0, 150))
    img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(img)
    top, bot = ((255, 222, 120), (214, 150, 40)) if state == 'g' else ((236, 70, 58), (140, 20, 24))
    for y in range(size):  # вертикальный градиент
        u = y / (size - 1)
        col = tuple(int(top[c] + (bot[c] - top[c]) * u) for c in range(3)) + (255,)
        d.line((pad + 4, pad + y, pad + size - 4, pad + y), fill=col)
    m = Image.new('L', img.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((pad, pad, pad + size, pad + size), radius=28, fill=255)
    base = Image.new('RGBA', img.size, (0, 0, 0, 0)); base.paste(img, (0, 0), m)
    img = Image.alpha_composite(Image.alpha_composite(Image.new('RGBA', img.size, (0, 0, 0, 0)),
                                                      sh.filter(ImageFilter.GaussianBlur(10))), base)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((pad, pad, pad + size, pad + size), radius=28,
                        outline=(255, 240, 200, 230) if state == 'g' else (255, 150, 140, 230), width=4)
    if state == 'r':  # трещина
        c = pad + size / 2
        pts = [(pad + 18, pad + 30), (c - 12, c - 6), (c + 6, c + 4), (c - 2, c + 22), (pad + size - 20, pad + size - 16)]
        d.line(pts, fill=(60, 6, 8, 255), width=6, joint='curve')
        d.line([(c + 6, c + 4), (pad + size - 24, pad + 34)], fill=(60, 6, 8, 255), width=4)
    f = font(INTER + 'InterDisplay-Black.otf', int(size * 0.5))
    d.text((pad + size / 2, pad + size / 2 + 4), str(n), font=f, anchor='mm',
           fill=(70, 40, 6) if state == 'g' else (255, 236, 230), stroke_width=0)
    G['capcache'][key] = img
    return img


def draw_tiles(canvas, t, o):
    """Ряд из шести плиток: уже пройденные — красные, плитка `turn` краснеет в момент `at`."""
    t0, t1 = o['t']
    n = o.get('n', 6); size = o.get('size', 150); gap = o.get('gap', 34)
    cy = o.get('y', 470)
    total = n * size + (n - 1) * gap
    k_out = 1 - smooth((t - (t1 - 0.35)) / 0.35)
    for i in range(n):
        u = (t - t0 - i * 0.07) / 0.35
        if u <= 0:
            continue
        state = 'r' if (i + 1) in o.get('red', []) or ((i + 1) == o.get('turn') and t >= o['at']) else 'g'
        img = tile_img(i + 1, state, size)
        sc = 0.6 + 0.4 * back(u)
        dx = 0
        if (i + 1) == o.get('turn') and o['at'] <= t < o['at'] + 0.45:  # толчок при покраснении
            w = (t - o['at']) / 0.45
            sc *= 1 + 0.18 * math.sin(math.pi * w)
            dx = 10 * math.sin(w * 6 * math.pi) * (1 - w)
        if abs(sc - 1) > 1e-3:
            img = img.resize((max(1, int(img.size[0] * sc)), max(1, int(img.size[1] * sc))), Image.BICUBIC)
        img = alpha_mul(img, smooth(u / 0.6) * k_out)
        cx = G['W'] / 2 - total / 2 + size / 2 + i * (size + gap) + dx
        canvas.alpha_composite(img, (int(cx - img.size[0] / 2), int(cy - img.size[1] / 2)))


def draw_card(canvas, t, o):
    t0, t1 = o['t']
    u = (t - t0) / 0.5
    k = smooth(u) * (1 - smooth((t - (t1 - 0.4)) / 0.4))
    img = G['cards'][o['img']]
    sc = 0.94 + 0.06 * smooth(u)
    if abs(sc - 1) > 1e-3:
        img = img.resize((int(img.size[0] * sc), int(img.size[1] * sc)), Image.BICUBIC)
    img = alpha_mul(img, k)
    cx, cy = o.get('center', [G['W'] / 2, 470])
    canvas.alpha_composite(img, (int(cx - img.size[0] / 2), int(cy - img.size[1] / 2)))


def draw_overlays(canvas, t, kinds):
    for o in G['spec'].get('overlays', []):
        if o['type'] in kinds and o['t'][0] <= t <= o['t'][1]:
            if o['type'] == 'tiles':
                draw_tiles(canvas, t, o)
            elif o['type'] == 'card':
                draw_card(canvas, t, o)


def black_level(t):
    k = 0.0
    for o in G['spec'].get('overlays', []):
        if o['type'] == 'black' and o['t'][0] <= t <= o['t'][1]:
            a, b = o['t']; f = o.get('fade', 0.35)
            k = max(k, smooth((t - a) / f) * (1 - smooth((t - (b - f)) / f)))
    return k


# ---------- субтитры ----------
def caption_groups(words, maxw=5):
    ws = []
    for w, a, b in words:
        if w.strip() in (':', ';', '—', '-') and ws:
            ws[-1] = [ws[-1][0] + ' ' + w.strip(), ws[-1][1], b]
        else:
            ws.append([w, a, b])
    groups, cur = [], []
    for w in ws:
        cur.append(w)
        if len(cur) >= maxw or w[0][-1] in '.,:;…?!':
            groups.append(cur); cur = []
    if cur:
        groups.append(cur)
    out = []
    for i, g in enumerate(groups):
        start = g[0][1]
        nxt = groups[i + 1][0][1] if i + 1 < len(groups) else g[-1][2] + 0.6
        end = nxt if nxt - g[-1][2] < 0.9 else g[-1][2] + 0.45
        out.append(dict(words=g, start=start, end=end))
    return out


UNIT = ['paix', 'et', 'salut', 'sur', 'lui']
WEAK = {'et', 'mais', 'qui', 'que', "qu'il", "qu'Il", 'pour', 'parce', 'car', 'avec', 'sans', 'puis', 'alors', 'quand', 'si', 'ou',
        'dans', 'devant', 'avant', 'après', 'contre', 'comme', 'à', 'au', 'aux', 'de', 'des', 'du', 'en', 'sur', 'vers'}


def caption_groups_meaning(words, maxw=7, maxc=None):
    """Субтитры по смыслу: целая фраза до знака препинания, без разрывов внутри
    «paix et salut sur lui», длинную фразу делим перед союзом."""
    ws = []
    i = 0
    while i < len(words):
        w, a, b = words[i]
        low = [x[0].strip(',.;:').lower() for x in words[i:i + 5]]
        if low == UNIT:
            last = words[i + 4]
            ws.append([' '.join(x[0] for x in words[i:i + 5]), a, last[2]]); i += 5; continue
        if w.strip() in (':', ';', '?', '!', '»', '—', '-', '…') and ws:
            ws[-1] = [ws[-1][0] + ' ' + w.strip(), ws[-1][1], b]
        elif ws and ws[-1][0].strip() == '«':
            ws[-1] = ['« ' + w, ws[-1][1], b]
        else:
            ws.append([w, a, b])
        i += 1

    def size(g):
        return sum(len(x[0].split()) for x in g)

    def is_end(x):
        return x[0].rstrip('»').rstrip()[-1:] in '.?!…'

    def is_soft(x):
        return x[0][-1:] in ',:;—'

    # 1) целые фразы между знаками препинания
    clauses, cur = [], []
    for j, w in enumerate(ws):
        if cur and w[0].startswith('«') and size(cur) >= 2:
            clauses.append(cur); cur = []
        cur.append(w)
        nxt = ws[j + 1][0] if j + 1 < len(ws) else ''
        if is_end(w) or (is_soft(w) and size(cur) >= 3 and not nxt.lower().startswith('paix et salut')):
            clauses.append(cur); cur = []
    if cur:
        clauses.append(cur)

    # 2) длинную фразу делим пополам по смыслу: перед союзом или предлогом ближе к середине
    def chars(g):
        return len(' '.join(x[0] for x in g))

    def split(g):
        too_long = maxc and chars(g) > maxc and len(g) >= 2  # узкий кадр: делим и по ширине
        if not too_long and (size(g) <= maxw + 2 or len(g) < 6):
            return [g]
        mid = len(g) / 2
        prep = {'à', 'de', 'des', 'du', 'au', 'aux', 'en', 'sur', 'vers', 'dans', 'le', 'la', 'les', 'un', 'une'}
        cands = [q for q in range(3, len(g) - 2)
                 if (g[q][0].lower() in WEAK or is_soft(g[q - 1])) and g[q - 1][0].lower() not in prep]
        if too_long:  # по ширине: строка не кончается служебным словом, лучше рвать на запятой
            glue = prep | {'ne', 'il', 'elle', 'je', 'tu', 'qui', 'que', 'et', 'sa', 'son', 'ses', 'ma', 'mon', 'tes',
                           'ton', 'ta', 'ce', 'cet', 'cette', 'à', 'pas', 'plus'}
            ok = [q for q in range(1, len(g)) if g[q - 1][0].lower().strip('«» ') not in glue]
            q = min(ok or range(1, len(g)), key=lambda q: abs(chars(g[:q]) - chars(g[q:])) / 8
                    - (1.5 if is_soft(g[q - 1]) else 0) - (1.0 if g[q][0].lower() in WEAK else 0))
            return split(g[:q]) + split(g[q:])
        q = min(cands, key=lambda q: abs(q - mid)) if cands else int(round(mid))
        q = min(max(q, 1), len(g) - 1)
        return split(g[:q]) + split(g[q:])

    groups = [p for c in clauses for p in split(c)]
    out = []
    for i, g in enumerate(groups):
        start = g[0][1]
        nxt = groups[i + 1][0][1] if i + 1 < len(groups) else g[-1][2] + 0.6
        end = nxt if nxt - g[-1][2] < 0.9 else g[-1][2] + 0.45
        out.append(dict(words=g, start=start, end=end))
    return out


def render_caption(gi, k):
    key = (gi, k)
    if key in G['capcache']:
        return G['capcache'][key]
    cs = G['spec'].get('captions', {})
    size = cs.get('size', 50)
    g = G['groups'][gi]['words']
    f = font(INTER + 'Inter-ExtraBold.otf', size)
    sp = f.getlength(' ')
    tw = sum(f.getlength(w[0]) for w in g) + sp * (len(g) - 1)
    while tw > G['W'] - 160 and size > 30:
        size -= 2; f = font(INTER + 'Inter-ExtraBold.otf', size); sp = f.getlength(' ')
        tw = sum(f.getlength(w[0]) for w in g) + sp * (len(g) - 1)
    pad = 30
    img = Image.new('RGBA', (int(tw + 2 * pad), size * 2 + 2 * pad), (0, 0, 0, 0))
    shadow = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ds = ImageDraw.Draw(shadow); d = ImageDraw.Draw(img)
    x = pad; base = pad + size * 1.2
    for i, (w, a, b) in enumerate(g):
        ds.text((x, base + 5), w, font=f, fill=(0, 0, 0, 170), anchor='ls', stroke_width=7, stroke_fill=(0, 0, 0, 170))
        col = COLORS['g'] if i == k else (255, 255, 255)
        d.text((x, base), w, font=f, fill=col, anchor='ls', stroke_width=6, stroke_fill=(10, 10, 16))
        x += f.getlength(w) + sp
    out = Image.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(6)), img)
    G['capcache'][key] = out
    return out


def draw_caption(canvas, t):
    cs = G['spec'].get('captions', {})
    for gi, g in enumerate(G['groups']):
        if g['start'] - 0.05 <= t < g['end']:
            k = 0
            for i, w in enumerate(g['words']):
                if t >= w[1] - 0.03:
                    k = i
            img = render_caption(gi, k)
            u = (t - (g['start'] - 0.05)) / 0.12
            img = alpha_mul(img, smooth(u))
            y = cs.get('baseline', 1012)
            canvas.alpha_composite(img, (int(G['W'] / 2 - img.size[0] / 2), int(y - 30 - img.size[1] * 0.6)))
            return


def bottom_gradient():
    W, H = G['W'], G['H']
    g = Image.new('L', (1, H), 0); px = g.load()
    y0 = int(H * 0.74)
    for y in range(y0, H):
        u = (y - y0) / (H - y0); px[0, y] = int(165 * u * u)
    a = g.resize((W, H))
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0)); img.putalpha(a)
    return img


def frame(t):
    bg = background(t).convert('RGBA')
    bg.alpha_composite(G['grad'])
    draw_overlays(bg, t, ('tiles', 'card'))
    draw_stamp(bg, t)
    draw_pills(bg, t)
    draw_caption(bg, t)
    sp = G['spec']
    fi, fo = sp.get('fade_in', 0.0), sp.get('fade_out', 0.0)
    k = 1.0
    if fi and t < fi:
        k = smooth(t / fi)
    if fo and t > sp['total'] - fo:
        k = min(k, 1 - smooth((t - (sp['total'] - fo)) / fo))
    k = min(k, 1 - black_level(t))
    out = bg.convert('RGB')
    if k < 0.999:
        out = Image.blend(Image.new('RGB', out.size, (0, 0, 0)), out, k)
    return out


def init(spec_path, frames, words_path):
    sp = json.load(open(spec_path))
    G.update(spec=sp, frames=frames, W=sp['W'], H=sp['H'], cache={}, fonts={}, capcache={})
    G['nframes'] = {s['dir']: len([f for f in os.listdir(os.path.join(frames, s['dir'])) if f.endswith('.jpg')])
                    for s in sp['shots'] if 'dir' in s}
    xf = sp.get('xfade', 0.5); n = len(sp['shots'])
    G['spans'] = [(0 if k == 0 else s['cut'][0] - xf / 2, sp['total'] if k == n - 1 else s['cut'][1] + xf / 2)
                  for k, s in enumerate(sp['shots'])]
    cs = sp.get('captions', {})
    wl = json.load(open(words_path))
    if wl and isinstance(wl[0], dict):
        wl = [[w['w'], w['s'], w['e']] for w in wl]
    t0, t1 = cs.get('voice_window', [None, None])
    if t0 is not None:  # кусок озвучки: сдвигаем время слов к началу ролика
        off = cs.get('voice_offset', t0)
        wl = [[w, a - off, b - off] for w, a, b in wl if a >= t0 - 0.01 and b <= t1 + 0.01]
    if cs.get('mode') == 'meaning':
        G['groups'] = caption_groups_meaning(wl, cs.get('max_words', 7), cs.get('max_chars'))
    else:
        G['groups'] = caption_groups(wl, cs.get('max_words', 5))
    G['pills'] = pill_layout()
    G['stamp'] = make_stamp(sp['stamp']) if sp.get('stamp') else None
    G['stamps'] = [make_stamp(st) for st in sp.get('stamps', [])]
    G['cards'] = {o['img']: Image.open(o['img'] if os.path.isabs(o['img']) else os.path.join(frames, o['img'])).convert('RGBA')
                  for o in sp.get('overlays', []) if o['type'] == 'card'}
    G['grad'] = bottom_gradient()


def seg_worker(args):
    spec_path, frames, words_path, out, i0, i1 = args
    init(spec_path, frames, words_path)
    sp = G['spec']; fps = sp.get('fps', 30)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                          '-s', '%dx%d' % (G['W'], G['H']), '-r', str(fps), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', out],
                         stdin=subprocess.PIPE)
    for i in range(i0, i1):
        p.stdin.write(frame(i / fps).tobytes())
    p.stdin.close(); p.wait()
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('spec'); ap.add_argument('frames_dir'); ap.add_argument('words'); ap.add_argument('out')
    ap.add_argument('--stills'); ap.add_argument('--workers', type=int, default=4)
    ap.add_argument('--frames', help='только кадры A:B (номера), чтобы заменить кусок готового ролика')
    a = ap.parse_args()
    if a.stills:
        init(a.spec, a.frames_dir, a.words)
        os.makedirs(a.out, exist_ok=True)
        for t in a.stills.split(','):
            frame(float(t)).save(os.path.join(a.out, 'still_%06.2f.jpg' % float(t)), quality=88)
        return
    sp = json.load(open(a.spec)); fps = sp.get('fps', 30)
    N = int(round(sp['total'] * fps))
    F0, F1 = 0, N
    if a.frames:
        F0, F1 = (int(x) for x in a.frames.split(':'))
    step = math.ceil((F1 - F0) / a.workers)
    tmp = a.out + '.parts'; os.makedirs(tmp, exist_ok=True)
    jobs = [(a.spec, a.frames_dir, a.words, os.path.join(tmp, 'p%02d.mp4' % k), F0 + k * step, min(F1, F0 + (k + 1) * step))
            for k in range(a.workers) if F0 + k * step < F1]
    with Pool(a.workers) as pool:
        parts = pool.map(seg_worker, jobs)
    lst = os.path.join(tmp, 'list.txt')
    with open(lst, 'w') as fh:
        fh.writelines("file '%s'\n" % os.path.abspath(x) for x in parts)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', a.out], check=True)
    print('video', a.out, F1 - F0, 'frames')


if __name__ == '__main__':
    main()
