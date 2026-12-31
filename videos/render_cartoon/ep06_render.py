#!/usr/bin/env python3
"""Сборщик кадров серии 6 (рендер серии 5 + оформление ep06_gfx); серии 5 (оформление ep05_gfx): картинки под голос с подъёмом камеры и частицами,
стыки «свет поднимается снизу вверх», перебивки «ISSUE n/5», заставки, крупные плашки крючка,
бирюзовые плашки, ленты-источники, пергамент с арабским текстом, субтитры по смыслу.

usage:
  ep05_render.py SPEC WORDS OUT.mp4 [--workers 4] [--range A:B]   (секунды)
  ep05_render.py SPEC WORDS OUTDIR --stills 1.0,6.5,...
"""
import argparse, json, math, os, subprocess, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ep06_gfx  # noqa: F401 — переопределяет оформление ep05_gfx
import ep05_gfx as gx
from cartoon import caption_groups_meaning

G = {}


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def smooth(u):
    u = clamp(u); return u * u * (3 - 2 * u)


def cache_get(key, fn, limit=60):
    c = G['cache']
    if key not in c:
        if len(c) > limit:
            c.pop(next(iter(c)))
        c[key] = fn()
    return c[key]


def load_img(path):
    def f():
        im = Image.open(path).convert('RGB')
        iw, ih = im.size; r = G['W'] / G['H']
        if abs(iw / ih - r) > 0.01:
            if iw / ih > r:
                nw = int(ih * r); im = im.crop(((iw - nw) // 2, 0, (iw - nw) // 2 + nw, ih))
            else:
                nh = int(iw / r); im = im.crop((0, (ih - nh) // 2, iw, (ih - nh) // 2 + nh))
        return im
    return cache_get(('img', path), f, 12)


def shot_frame(k, t):
    s = G['spec']['shots'][k]; W, H = G['W'], G['H']
    a, b = G['spans'][k]
    u = clamp((t - a) / max(b - a, 1e-6))
    img = load_img(s['img'])
    z0, z1 = s.get('zoom', [1.08, 1.08])
    u2 = smooth(u) * 0.5 + u * 0.5
    z = z0 + (z1 - z0) * u2
    f = s.get('focus', [[0.5, 0.5], [0.5, 0.5]])
    fx = f[0][0] + (f[1][0] - f[0][0]) * u2; fy = f[0][1] + (f[1][1] - f[0][1]) * u2
    iw, ih = img.size
    w, h = iw / z, ih / z
    x0 = clamp(fx * iw - w / 2, 0, iw - w); y0 = clamp(fy * ih - h / 2, 0, ih - h)
    out = img.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + w, y0 + h)).convert('RGBA')
    gx.particles(out, t, s.get('fx', 'dust'), seed_val=k)
    return out


def rise_masks(u):
    """Маска «свет поднимается снизу вверх» и маска светлой кромки для доли перехода u."""
    H = G['H']; band = 0.45
    yb = 1 - np.arange(H) / (H - 1)          # 0 внизу, 1 вверху
    m = np.clip((u * (1 + band) - yb) / band, 0, 1)
    edge = 4 * m * (1 - m)
    mi = Image.fromarray((m * 255).astype(np.uint8).reshape(H, 1)).resize((G['W'], H), Image.BILINEAR)
    ei = Image.fromarray((edge * 255 * 0.32).astype(np.uint8).reshape(H, 1)).resize((G['W'], H), Image.BILINEAR)
    return mi, ei


def blend_rise(old, new, u):
    mi, ei = rise_masks(smooth(u))
    out = Image.composite(new, old, mi)
    glow = Image.new('RGBA', out.size, gx.AMBER_L + (0,)); glow.putalpha(ei)
    out.alpha_composite(glow)
    return out


def background(t):
    shots = G['spec']['shots']; xf = G['spec'].get('xfade', 0.7)
    k = len(shots) - 1
    for i, s in enumerate(shots):
        if t < s['cut'][1]:
            k = i; break
    a, b = shots[k]['cut']
    if k > 0 and t < a + xf / 2 and not shots[k].get('hard'):
        u = (t - (a - xf / 2)) / xf
        return blend_rise(shot_frame(k - 1, t), shot_frame(k, t), u)
    if k + 1 < len(shots) and t > b - xf / 2 and not shots[k + 1].get('hard'):
        u = (t - (b - xf / 2)) / xf
        return blend_rise(shot_frame(k, t), shot_frame(k + 1, t), u)
    return shot_frame(k, t)


def bottom_grad():
    W, H = G['W'], G['H']
    g = Image.new('RGBA', (W, 300), (4, 18, 28, 0))
    m = Image.new('L', (1, 300))
    for y in range(300):
        m.putpixel((0, y), int(150 * (y / 299) ** 1.6))
    g.putalpha(m.resize((W, 300)))
    return g


def active(lst, t):
    return [o for o in lst if o['start'] <= t < o['end']]


def fade(lay, a):
    if a < 0.999:
        lay = lay.copy(); lay.putalpha(lay.getchannel('A').point(lambda v: int(v * a)))
    return lay


def draw_plates(img, t):
    for o in active(G['spec'].get('plates', []), t):
        lay = cache_get(('plate', o['text']), lambda: gx.plate_layer(o['text']))
        a = min(1.0 if o['start'] < 0 else smooth((t - o['start']) / 0.2), smooth((o['end'] - t) / 0.2))
        s = 1.0 if o['start'] < 0 else 0.9 + 0.1 * gx.back_out(clamp((t - o['start']) / 0.3))
        l2 = lay if abs(s - 1) < 1e-3 else lay.resize((int(lay.width * s), int(lay.height * s)), Image.BILINEAR)
        img.alpha_composite(fade(l2, a), ((G['W'] - l2.width) // 2, 70 + (lay.height - l2.height) // 2))


def draw_pills(img, t):
    for o in active(G['spec'].get('pills', []), t):
        lay, x, y = cache_get(('pill', o['text'], o.get('row', 0)),
                              lambda: gx.pill_layer(o['text'], G['W'] / 2, 112 + 112 * o.get('row', 0), 56))
        a = min(smooth((t - o['start']) / 0.3), smooth((o['end'] - t) / 0.3))
        img.alpha_composite(fade(lay, a), (x, int(y + (1 - a) * 16)))


def draw_arabic(img, t):
    for o in active(G['spec'].get('cardsar', []), t):
        lay, x, y = cache_get(('ar', o['ar']), lambda: gx.parchment_layer(o['ar'], o['tr'], cy=450))
        a = min(smooth((t - o['start']) / 0.45), smooth((o['end'] - t) / 0.4))
        img.alpha_composite(fade(lay, a), (x, int(y + (1 - a) * 24)))


def draw_ribbons(img, t):
    for o in active(G['spec'].get('ribbons', []), t):
        lay = cache_get(('rib', tuple(o['lines'])), lambda: gx.ribbon_layer(o['lines']))
        din = gx.back_out(clamp((t - o['start']) / 0.5), 1.2)
        dout = smooth((o['end'] - t) / 0.35)
        k = min(din, dout)
        y = int(-lay.height * (1 - k)) - 6
        img.alpha_composite(lay, (G['W'] - lay.width - 26, y))


def draw_caption(img, t):
    for gi, g in enumerate(G['groups']):
        if g['start'] <= t < g['end']:
            ws = g['words']; cur = 0
            for j, w in enumerate(ws):
                if t >= w[1]:
                    cur = j
            lay, x, y = cache_get(('cap', gi, cur), lambda: gx.caption_layer([w[0] for w in ws], cur), 40)
            img.alpha_composite(lay, (x, y))
            return


def card_frame(t):
    for c in G['spec'].get('cards', []):
        if c['start'] <= t < c['start'] + c['dur']:
            u = t - c['start']
            if c['type'] == 'issue':
                return gx.issue_card(c['n'], c['title'], c.get('sub'), u, c['dur'])
            if c['type'] == 'title':
                return gx.title_card(u, c['dur'])
            if c['type'] == 'end':
                return gx.end_card(u, c['dur'])
            if c['type'] == 'black':
                return Image.new('RGBA', (G['W'], G['H']), (0, 0, 0, 255))
    return None


def after_card(t):
    """После перебивки кадр проявляется из янтарного света, после затемнения — из чёрного."""
    for c in G['spec'].get('cards', []):
        e = c['start'] + c['dur']
        if c['type'] in ('issue', 'title') and e <= t < e + 0.4:
            return 1 - smooth((t - e) / 0.4)
        if c['type'] == 'black' and e <= t < e + 0.3:
            return -(1 - smooth((t - e) / 0.3))
    return 0.0


def frame(t):
    c = card_frame(t)
    if c is not None:
        return c.convert('RGB')
    img = background(t)
    img.alpha_composite(G['grad'], (0, G['H'] - 300))
    draw_plates(img, t)
    draw_pills(img, t)
    draw_arabic(img, t)
    draw_ribbons(img, t)
    draw_caption(img, t)
    k = after_card(t)
    if k > 0:
        img = Image.blend(img, Image.new('RGBA', img.size, gx.AMBER_L + (255,)), k)
    elif k < 0:
        img = Image.blend(img, Image.new('RGBA', img.size, (0, 0, 0, 255)), -k)
    return img.convert('RGB')


def init(spec_path, words_path):
    sp = json.load(open(spec_path))
    G.update(spec=sp, W=sp['W'], H=sp['H'], cache={})
    xf = sp.get('xfade', 0.7); n = len(sp['shots'])
    G['spans'] = [(0 if k == 0 else s['cut'][0] - xf / 2, sp['total'] if k == n - 1 else s['cut'][1] + xf / 2)
                  for k, s in enumerate(sp['shots'])]
    wl = json.load(open(words_path))
    cs = sp.get('captions', {})
    G['groups'] = caption_groups_meaning(wl, cs.get('max_words', 7), cs.get('max_chars', 46))
    G['grad'] = bottom_grad()


def seg_worker(args):
    spec_path, words_path, out, i0, i1 = args
    init(spec_path, words_path)
    fps = G['spec'].get('fps', 30)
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
    ap.add_argument('spec'); ap.add_argument('words'); ap.add_argument('out')
    ap.add_argument('--stills'); ap.add_argument('--workers', type=int, default=4)
    ap.add_argument('--range', help='только кусок A:B (секунды)')
    a = ap.parse_args()
    if a.stills:
        init(a.spec, a.words); os.makedirs(a.out, exist_ok=True)
        for t in a.stills.split(','):
            frame(float(t)).save(os.path.join(a.out, 'still_%06.2f.jpg' % float(t)), quality=88)
        return
    sp = json.load(open(a.spec)); fps = sp.get('fps', 30)
    F0, F1 = 0, int(round(sp['total'] * fps))
    if a.range:
        x, y = (float(v) for v in a.range.split(':')); F0, F1 = int(round(x * fps)), int(round(y * fps))
    step = math.ceil((F1 - F0) / a.workers)
    tmp = a.out + '.parts'; os.makedirs(tmp, exist_ok=True)
    jobs = [(a.spec, a.words, os.path.join(tmp, 'p%02d.mp4' % k), F0 + k * step, min(F1, F0 + (k + 1) * step))
            for k in range(a.workers) if F0 + k * step < F1]
    with Pool(len(jobs)) as pool:
        parts = pool.map(seg_worker, jobs)
    lst = os.path.join(tmp, 'list.txt')
    with open(lst, 'w') as fh:
        fh.writelines("file '%s'\n" % os.path.abspath(x) for x in parts)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', a.out], check=True)
    print('video', a.out, F1 - F0, 'frames')


if __name__ == '__main__':
    main()
