#!/usr/bin/env python3
"""Сборщик кадров серии 4 (оформление ep04_gfx): картинки и клипы под голос,
перебивки «ACTION n/7», заставки, изумрудные плашки, круглые печати,
карточки зикров, субтитры по смыслу.

usage:
  ep04_render.py SPEC WORDS OUT.mp4 [--workers 4] [--range A:B]   (секунды)
  ep04_render.py SPEC WORDS OUTDIR --stills 1.0,6.5,...
SPEC — json от ep04_build.py, WORDS — [[слово, начало, конец], ...] во времени ролика.
"""
import argparse, json, math, os, subprocess, sys
from multiprocessing import Pool
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ep04_gfx as gx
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
    if 'clip' in s:
        n = G['nclip'][s['clip']]
        fi = clamp((s.get('src0', 0.0) + (t - s['cut'][0]) * s.get('speed', 1.0)) * s.get('src_fps', 24), 0, n - 1)
        i0 = int(fi); fr = fi - i0; i1 = min(i0 + 1, n - 1)
        img = load_img(os.path.join(s['clip'], '%04d.jpg' % (i0 + 1)))
        if fr > 0.05 and i1 != i0:
            img = Image.blend(img, load_img(os.path.join(s['clip'], '%04d.jpg' % (i1 + 1))), fr)
        z0, z1 = s.get('zoom', [1.0, 1.03])
    else:
        img = load_img(s['img'])
        z0, z1 = s.get('zoom', [1.08, 1.08])
    u2 = smooth(u) * 0.5 + u * 0.5
    z = z0 + (z1 - z0) * u2
    f = s.get('focus', [[0.5, 0.5], [0.5, 0.5]])
    fx = f[0][0] + (f[1][0] - f[0][0]) * u2; fy = f[0][1] + (f[1][1] - f[0][1]) * u2
    iw, ih = img.size
    w, h = iw / z, ih / z
    x0 = clamp(fx * iw - w / 2, 0, iw - w); y0 = clamp(fy * ih - h / 2, 0, ih - h)
    return img.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + w, y0 + h)).convert('RGBA')


def background(t):
    shots = G['spec']['shots']; xf = G['spec'].get('xfade', 0.6)
    k = len(shots) - 1
    for i, s in enumerate(shots):
        if t < s['cut'][1]:
            k = i; break
    a, b = shots[k]['cut']
    cur = shot_frame(k, t)
    lift = 0.0
    if k > 0 and t < a + xf / 2 and not shots[k].get('hard'):
        u = smooth((t - (a - xf / 2)) / xf)
        cur = Image.blend(shot_frame(k - 1, t), cur, u); lift = math.sin(math.pi * u)
    elif k + 1 < len(shots) and t > b - xf / 2 and not shots[k + 1].get('hard'):
        u = smooth((t - (b - xf / 2)) / xf)
        cur = Image.blend(cur, shot_frame(k + 1, t), u); lift = math.sin(math.pi * u)
    if lift > 0.01:  # тёплая вспышка света на стыке — не как простое растворение в серии 3
        cur = Image.blend(cur, Image.new('RGBA', cur.size, (255, 238, 200, 255)), 0.16 * lift)
    if 'clip' not in shots[k]:
        gx.motes_fast(cur, t, seed_val=k)
    return cur


def bottom_grad():
    W, H = G['W'], G['H']
    g = Image.new('RGBA', (W, 300), (40, 24, 10, 0))
    m = Image.new('L', (1, 300))
    for y in range(300):
        m.putpixel((0, y), int(130 * (y / 299) ** 1.6))
    g.putalpha(m.resize((W, 300)))
    return g


def active(lst, t):
    return [o for o in lst if o['start'] <= t < o['end']]


def draw_pills(img, t):
    for o in active(G['spec'].get('pills', []), t):
        lay, x, y = cache_get(('pill', o['text'], o.get('row', 0)),
                              lambda: gx.pill_layer(o['text'], G['W'] / 2, 112 + 112 * o.get('row', 0), 58))
        a = min(smooth((t - o['start']) / 0.3), smooth((o['end'] - t) / 0.3))
        if a < 0.999:
            lay = lay.copy(); lay.putalpha(lay.getchannel('A').point(lambda v: int(v * a)))
        img.alpha_composite(lay, (x, int(y + (1 - a) * -14)))


def draw_dhikr(img, t):
    for o in active(G['spec'].get('dhikr', []), t):
        lay, x, y = cache_get(('dhikr', o['ar']), lambda: gx.dhikr_layer(o['ar'], o['tr'], cy=o.get('cy', 450)))
        a = min(smooth((t - o['start']) / 0.45), smooth((o['end'] - t) / 0.4))
        if a < 0.999:
            lay = lay.copy(); lay.putalpha(lay.getchannel('A').point(lambda v: int(v * a)))
        img.alpha_composite(lay, (x, int(y + (1 - a) * 24)))


def draw_stamps(img, t):
    for o in active(G['spec'].get('stamps', []), t):
        base = cache_get(('stamp', tuple(o['lines'])), lambda: gx.medallion_layer(o['lines'], r=140))
        u = (t - o['start']) / 0.45
        s = 1.6 - 0.6 * gx.back_out(u, 2.2) if u < 1 else 1.0
        a = min(clamp(u * 3), smooth((o['end'] - t) / 0.3))
        lay = base
        if abs(s - 1) > 1e-3:
            lay = base.resize((max(1, int(base.width * s)), max(1, int(base.height * s))), Image.BILINEAR)
        if a < 0.999:
            lay = lay.copy(); lay.putalpha(lay.getchannel('A').point(lambda v: int(v * a)))
        cx, cy = o.get('pos', (1675, 690))
        img.alpha_composite(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)))


def draw_caption(img, t):
    for gi, g in enumerate(G['groups']):
        if g['start'] <= t < g['end']:
            ws = g['words']; cur = 0
            for j, w in enumerate(ws):
                if t >= w[1]:
                    cur = j
            if any(o['start'] <= t < o['end'] for o in G['spec'].get('dhikr', [])) and G['spec'].get('caption_with_dhikr') is False:
                return
            lay, x, y = cache_get(('cap', gi, cur), lambda: gx.caption_layer([w[0] for w in ws], cur), 40)
            img.alpha_composite(lay, (x, y))
            return


def card_frame(t):
    for c in G['spec'].get('cards', []):
        if c['start'] <= t < c['start'] + c['dur']:
            u = t - c['start']
            if c['type'] == 'action':
                return gx.action_card(c['n'], c['title'], c.get('sub'), u, c['dur'], G['sand'])
            if c['type'] == 'title':
                return gx.title_card(u, c['dur'], G['sand'])
            if c['type'] == 'end':
                return gx.end_card(u, c['dur'], G['sand'])
            if c['type'] == 'black':
                return Image.new('RGBA', (G['W'], G['H']), (0, 0, 0, 255))
    return None


def after_card(t):
    """Сразу после светлой карточки кадр проявляется из кремового света."""
    for c in G['spec'].get('cards', []):
        e = c['start'] + c['dur']
        if c['type'] in ('action', 'title') and e <= t < e + 0.35:
            return 1 - smooth((t - e) / 0.35)
        if c['type'] == 'black' and e <= t < e + 0.3:
            return -(1 - smooth((t - e) / 0.3))
    return 0.0


def frame(t):
    c = card_frame(t)
    if c is not None:
        return c.convert('RGB')
    img = background(t)
    img.alpha_composite(G['grad'], (0, G['H'] - 300))
    p = G['spec'].get('plate')
    if p and p['start'] <= t < p['end']:  # крупная плашка крючка — сразу с первого кадра
        lay = cache_get(('plate', p['text']), lambda: gx.plate_layer(p['text']))
        a = smooth((p['end'] - t) / 0.3)
        if a < 0.999:
            lay = lay.copy(); lay.putalpha(lay.getchannel('A').point(lambda v: int(v * a)))
        img.alpha_composite(lay, ((G['W'] - lay.width) // 2, 70))
    draw_pills(img, t)
    draw_dhikr(img, t)
    draw_stamps(img, t)
    draw_caption(img, t)
    k = after_card(t)
    if k > 0:
        img = Image.blend(img, Image.new('RGBA', img.size, (255, 244, 220, 255)), k)
    elif k < 0:
        img = Image.blend(img, Image.new('RGBA', img.size, (0, 0, 0, 255)), -k)
    return img.convert('RGB')


def init(spec_path, words_path):
    sp = json.load(open(spec_path))
    G.update(spec=sp, W=sp['W'], H=sp['H'], cache={})
    xf = sp.get('xfade', 0.6); n = len(sp['shots'])
    G['spans'] = [(0 if k == 0 else s['cut'][0] - xf / 2, sp['total'] if k == n - 1 else s['cut'][1] + xf / 2)
                  for k, s in enumerate(sp['shots'])]
    G['nclip'] = {s['clip']: len([f for f in os.listdir(s['clip']) if f.endswith('.jpg')]) for s in sp['shots'] if 'clip' in s}
    wl = json.load(open(words_path))
    cs = sp.get('captions', {})
    G['groups'] = caption_groups_meaning(wl, cs.get('max_words', 7), cs.get('max_chars', 46))
    G['grad'] = bottom_grad()
    G['sand'] = gx.sand_bg(G['W'], G['H'])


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
