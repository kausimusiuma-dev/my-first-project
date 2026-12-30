#!/usr/bin/env python3
"""Серия 4: 7 Shorts 9:16 по ~25 с. Каждый: свой озвученный крючок (крупная плашка с первого кадра)
→ суть дела из лонга (хадис, источник, печать, карточка зикра) → озвученный переход на лонг
и плашка « VIDÉO COMPLÈTE ↓ ».

usage: ep04_shorts.py LAYOUT_DIR HOOK_RESULT.json HOOK.mp3 PICS CLIPS OUT_DIR [s1 s2 ...]
  LAYOUT_DIR — папка ep04_build.py (spec.json, words.json, voice.wav — время готового лонга).
  HOOK_* — озвучка крючков Shorts и фразы-перехода (заказ Lumean 01a2c0d8).
  В OUT_DIR/<id>/: spec.json, words.json, voice.wav, cues.json, video.mp4; дальше sfx.py и mix.py.
"""
import json, os, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ep04_gfx as gx

SR = 48000
W, H = 1080, 1920
GAP = 0.22      # тишина между кусками
END_TAIL = 0.55  # хвост после последней фразы
END_FR = "Les six autres actions sont dans la vidéo complète"

# Куски суть — (первые слова, последние слова) так, как они звучат в лонге.
SHORTS = {
    's1': dict(n=1, hook=('Deux mots', 'ta balance penche.'), plate='3 SECONDES\n= UNE MONTAGNE ?', hook_img='E15',
               core=[("Le Prophète, paix et salut sur lui, a dit : « Deux paroles", "aimées du Tout-Miséricordieux."),
                     ("Rapporté par al-Boukhari et Muslim.", "Rapporté par al-Boukhari et Muslim."),
                     ("Leur sens", "Gloire à Allah, l'Immense.")]),
    's2': dict(n=2, hook=('Une phrase que tu dis', 'remplit toute ta balance.'), plate='UNE PHRASE\nQUI REMPLIT TA BALANCE', hook_img='E18',
               core=[("Le Prophète, paix et salut sur lui, a dit : « La purification", "remplit la balance."),
                     ("Rapporté par Muslim.", "Rapporté par Muslim."),
                     ("Son sens : la louange", "est à Allah."),
                     ("Toute la balance.", "Remplie.")]),
    's3': dict(n=3, hook=('Le tiers du Coran… en quelques', 'quelques secondes'), plate='LE TIERS DU CORAN\nEN QUELQUES SECONDES ?', hook_img='E32',
               core=[("La sourate Al-Ikhlâs", "La sourate Al-Ikhlâs"),
                     ("Le Prophète, paix et salut sur lui, a dit : « Par Celui", "Rapporté par al-Boukhari."),
                     ("Les savants précisent", "pas du reste.")]),
    's4': dict(n=4, hook=('Un trésor du Paradis', 'peut te voler.'), plate='UN TRÉSOR\nQU\'ON NE PEUT PAS VOLER', hook_img='E44',
               core=[("Abou Moussa al-Ach'ari", "trésors du Paradis ?"),
                     ("Et il lui a appris une phrase.", "Rapporté par al-Boukhari et Muslim.")]),
    's5': dict(n=5, hook=('Le plus lourd sur ta balance', 'que tu crois.'), plate='LE PLUS LOURD\nSUR TA BALANCE ?', hook_img='E57',
               core=[("Le Prophète, paix et salut sur lui, a dit : « Il n'y a rien", "qui l'a jugé authentique."),
                     ("Aujourd'hui : un sourire", "par le plus léger.")]),
    's6': dict(n=6, hook=('Un geste de deux secondes', 'se promène au Paradis.'), plate='UN GESTE\nDE DEUX SECONDES', hook_img='E68',
               core=[("Le Prophète, paix et salut sur lui, a dit : « J'ai vu", "Rapporté par Muslim."),
                     ("Aujourd'hui, c'est une bouteille", "sur le trottoir."),
                     ("Tu te baisses", "Sauf Allah.")]),
    's7': dict(n=7, hook=('Quelques minutes de prière', 'comme Ouhoud.'), plate='QUELQUES MINUTES\n= UNE MONTAGNE', hook_img='Q05',
               core=[("le Prophète, paix et salut sur lui, a dit : « Celui qui assiste", "aura deux qirâts."),
                     ("Et dans une version de Muslim", "Rapporté par al-Boukhari et Muslim."),
                     ("Pour une prière de quelques", "de quelques minutes.")],
               stamp=['Al-Boukhari n°1325', 'Muslim n°945']),
}
END_IMG = 'E97'
# центр вертикального кадра по ширине картинки (0..1): у весов — чаша с зёрнышком, а не столб
VCX = {'c1': 0.33, 'Q03.png': 0.33, 'E03.png': 0.30, 'E18.png': 0.68, 'E19.png': 0.42, 'E22.png': 0.27,
       'E33.png': 0.32, 'E46.png': 0.42, 'E57.png': 0.33, 'E58.png': 0.55, 'E66.png': 0.30, 'E70.png': 0.30,
       'E78.png': 0.42, 'E85.png': 0.34, 'Q07.png': 0.30, 'E42.png': 0.30}


def norm(s):
    s = s.lower().replace('’', "'")
    return ''.join(c for c in s if c.isalnum())


def find_seq(words, phrase, k0=0):
    toks = [norm(x) for x in phrase.split() if norm(x)]
    wn = [norm(w[0]) for w in words]
    for k in range(k0, len(words)):
        q, m, first = k, 0, None
        while q < len(words) and m < len(toks):
            if not wn[q]:
                q += 1; continue
            if wn[q] != toks[m]:
                break
            if first is None:
                first = q
            q += 1; m += 1
        if m == len(toks):
            return first, q - 1
    raise ValueError('не найдено: ' + phrase)


def read_audio(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32)


def fade(x, a=0.02, b=0.04):
    x = x.copy(); na, nb = int(a * SR), int(b * SR)
    if len(x) > na + nb:
        x[:na] *= np.linspace(0, 1, na); x[-nb:] *= np.linspace(1, 0, nb)
    return x


def build(layout, hook_res, hook_mp3, pics, clips, out_dir, sid):
    cfg = SHORTS[sid]
    sp = json.load(open(os.path.join(layout, 'spec.json')))
    lw = json.load(open(os.path.join(layout, 'words.json')))
    lv = read_audio(os.path.join(layout, 'voice.wav'))
    hw = [[w['word'], w['start'], w['end']] for w in json.load(open(hook_res))['words']]
    hv = read_audio(hook_mp3)

    def cut_pts(words, i0, i1):
        a = words[i0][1]; b = words[i1][2]
        p = i0 - 1
        while p > 0 and not norm(words[p][0]):
            p -= 1
        q = i1 + 1
        while q < len(words) and not norm(words[q][0]):
            q += 1
        pa = words[p][2] if i0 > 0 else 0.0
        nb = words[q][1] if q < len(words) else b + 0.4
        return max(pa + 0.03, a - 0.08), min(nb - 0.03, b + 0.14)

    # ---- куски: крючок, суть, переход ----
    segs = []
    k0 = next(i for i, w in enumerate(hw) if norm(w[0]) == 'jours') + 1  # после крючка лонга
    i0, _ = find_seq(hw, cfg['hook'][0], k0)
    _, j = find_seq(hw, cfg['hook'][1], i0)
    a, b = cut_pts(hw, i0, j)
    segs.append(dict(kind='hook', src='hook', a=a, b=b, words=[w for w in hw[i0:j + 1]]))
    k = 0
    for fa, fb in cfg['core']:
        s0, _ = find_seq(lw, fa, k)
        _, s1 = find_seq(lw, fb, s0)
        k = s1 + 1
        a, b = cut_pts(lw, s0, s1)
        ws = [list(w) for w in lw[s0:s1 + 1]]
        ws[0][0] = ws[0][0][:1].upper() + ws[0][0][1:]
        segs.append(dict(kind='core', src='long', a=a, b=b, words=ws))
    e0, _ = find_seq(hw, END_FR, 0)
    e1 = len(hw) - 1
    a, b = cut_pts(hw, e0, e1)
    segs.append(dict(kind='end', src='hook', a=a, b=b, words=hw[e0:e1 + 1]))

    # ---- звук и время шортса ----
    parts, t = [], 0.0
    for s in segs:
        v = hv if s['src'] == 'hook' else lv
        x = fade(v[int(s['a'] * SR):int(s['b'] * SR)])
        s['o'] = t
        parts += [x, np.zeros(int(GAP * SR), np.float32)]
        t += len(x) / SR + GAP
    total = round(t - GAP + END_TAIL, 3)
    vv = np.concatenate(parts)
    n = int(total * SR); vv = np.pad(vv, (0, max(0, n - len(vv))))[:n]
    od = os.path.join(out_dir, sid); os.makedirs(od, exist_ok=True)
    pcm = (np.clip(np.stack([vv, vv], 1), -1, 1) * 32767).astype('<i2')
    wf = wave.open(os.path.join(od, 'voice.wav'), 'wb'); wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes(pcm.tobytes()); wf.close()

    def m(s, x):
        return round(s['o'] + x - s['a'], 3)

    words = []
    for s in segs:
        words += [[w, m(s, a), m(s, b)] for w, a, b in s['words']]
    json.dump(words, open(os.path.join(od, 'words.json'), 'w'), ensure_ascii=False)

    # ---- картинки ----
    def shot_of(src):
        if src.startswith('clip:'):
            return dict(clip=os.path.join(clips, src[5:]), src_fps=24, zoom=[1.0, 1.06], focus=[[0.5, 0.5], [0.5, 0.5]])
        return dict(img=os.path.join(pics, src + '.png'), zoom=[1.04, 1.16], focus=[[0.5, 0.5], [0.5, 0.48]])

    shots = []
    hs, es = segs[0], segs[-1]
    shots.append(dict(shot_of(cfg['hook_img']), cut=[0.0, segs[1]['o'] - GAP / 2]))
    for s in segs[1:-1]:
        for x in sp['shots']:
            x0, x1 = max(s['a'], x['cut'][0]), min(s['b'], x['cut'][1])
            if x1 - x0 > 0.05:
                y = {k: v for k, v in x.items() if k not in ('cut', 'hard')}
                if 'clip' in y:
                    y['src0'] = (y.get('src0', 0.0) + (x0 - x['cut'][0]) * y.get('speed', 1.0))
                shots.append(dict(y, cut=[m(s, x0), m(s, x1)]))
    shots.append(dict(shot_of(END_IMG), cut=[es['o'] - GAP / 2, total]))
    for i in range(1, len(shots)):
        shots[i]['cut'][0] = shots[i - 1]['cut'][1]
    merged = []
    for s in shots:  # короткие обрывки отдаём соседу, одинаковые соседние склеиваем
        if merged and (s['cut'][1] - s['cut'][0] < 0.8 or s.get('img', s.get('clip')) == merged[-1].get('img', merged[-1].get('clip'))):
            merged[-1]['cut'][1] = s['cut'][1]
        else:
            merged.append(s)
    for s in merged:
        if 'clip' in s:
            nfr = len([f for f in os.listdir(s['clip']) if f.endswith('.jpg')]) / s['src_fps']
            d = s['cut'][1] - s['cut'][0] + 0.6
            left = nfr - s.get('src0', 0.0)
            s['speed'] = round(min(1.0, (left - 0.1) / d), 3) if d > left - 0.1 else s.get('speed', 1.0)

    # ---- плашки, печати, зикры из лонга ----
    def remap(lst):
        res = []
        for o in lst:
            for s in segs[1:-1]:
                x0, x1 = max(s['a'], o['start']), min(s['b'] + 0.25, o['end'])
                if x1 - x0 > 0.3:
                    res.append(dict(o, start=m(s, x0), end=m(s, x1)))
        out = []
        for o in sorted(res, key=lambda o: o['start']):  # один и тот же объект на соседних кусках — без мигания
            key = o.get('text') or o.get('ar') or tuple(o.get('lines', []))
            if out and (out[-1].get('text') or out[-1].get('ar') or tuple(out[-1].get('lines', []))) == key \
                    and o['start'] - out[-1]['end'] < 0.8:
                out[-1]['end'] = max(out[-1]['end'], o['end'])
            else:
                out.append(o)
        return out
    pills = remap(sp.get('pills', []))
    pills = [o for o in pills if not o['text'].startswith('ACTION')]
    stamps = remap(sp.get('stamps', []))
    if cfg.get('stamp') and not stamps:
        s = segs[1]; stamps = [dict(lines=cfg['stamp'], start=m(s, s['a']) + 1.0, end=segs[-2]['o'] + (segs[-2]['b'] - segs[-2]['a']))]
    dhikr = remap(sp.get('dhikr', []))
    core0, core1 = segs[1]['o'], es['o'] - GAP / 2
    spec = dict(W=W, H=H, fps=30, total=total, xfade=0.5, shots=merged, cards=[],
                pills=pills, stamps=stamps, dhikr=dhikr,
                plate=dict(text=cfg['plate'], start=0.0, end=core0 - 0.1),
                header=dict(text='ACTION %d/7' % cfg['n'], start=core0 - 0.1, end=core1),
                endplate=dict(start=es['o'] - 0.05, end=total),
                captions=dict(max_words=5, max_chars=22))
    json.dump(spec, open(os.path.join(od, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
    cues = [dict(t=0.02, type='whoosh', g=0.4), dict(t=core0 - 0.1, type='ding', g=0.4),
            dict(t=es['o'] - 0.05, type='whoosh', g=0.4), dict(t=es['o'] + 0.35, type='chime', g=0.45)]
    cues += [dict(t=o['start'], type='stamp', g=0.5) for o in stamps]
    cues += [dict(t=o['start'], type='chime', g=0.28) for o in dhikr]
    cues += [dict(t=o['start'], type='pop', g=0.22) for o in pills]
    json.dump(dict(cues=sorted(cues, key=lambda c: c['t'])), open(os.path.join(od, 'cues.json'), 'w'))
    print(sid, 'total %.2f' % total, 'shots', len(merged), 'pills', len(pills), 'stamps', len(stamps), 'dhikr', len(dhikr),
          '| hook %.2f core %.2f end %.2f' % (segs[0]['b'] - segs[0]['a'], sum(s['b'] - s['a'] for s in segs[1:-1]), es['b'] - es['a']))
    return od


# ---------------- кадры ----------------
R = None
L = {}


def fit(lay, maxw):
    if lay.width > maxw:
        r = maxw / lay.width
        lay = lay.resize((int(lay.width * r), int(lay.height * r)), Image.LANCZOS)
    return lay


def alpha(lay, a):
    if a >= 0.999:
        return lay
    lay = lay.copy(); lay.putalpha(lay.getchannel('A').point(lambda v: int(v * a))); return lay


plate_layer = gx.plate_layer


def endplate_layer():
    lay = plate_layer('VIDÉO COMPLÈTE', 96, sub='7 petites actions qui pèsent des montagnes')
    f = gx.font('InterDisplay-Black.otf', 150)
    arr = Image.new('RGBA', (200, 200), (0, 0, 0, 0))
    d = ImageDraw.Draw(arr)
    # стрелка вниз: золотой круг с треугольником
    d.ellipse((10, 10, 190, 190), fill=gx.GOLD + (255,), outline=gx.CREAM + (255,), width=6)
    d.polygon([(60, 80), (140, 80), (100, 145)], fill=gx.EMERALD_D + (255,))
    d.rectangle((88, 45, 112, 85), fill=gx.EMERALD_D + (255,))
    out = Image.new('RGBA', (max(lay.width, 200), lay.height + 220), (0, 0, 0, 0))
    out.alpha_composite(lay, ((out.width - lay.width) // 2, 0))
    out.alpha_composite(arr, ((out.width - 200) // 2, lay.height + 10))
    return out


def vgrad():
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    m = Image.new('L', (1, H))
    for y in range(H):
        top = max(0.0, 1 - y / 520) ** 1.8 * 120
        bot = max(0.0, (y - 1120) / 800) ** 1.5 * 170
        m.putpixel((0, y), int(min(200, top + bot)))
    g = Image.new('RGBA', (W, H), (30, 18, 8, 255)); g.putalpha(m.resize((W, H)))
    return g


def frame(t):
    G = R.G; sp = G['spec']
    img = R.background(t)
    img.alpha_composite(L['grad'])
    sm = R.smooth
    # плашка крючка — сразу с первого кадра
    p = sp['plate']
    if p['start'] <= t < p['end']:
        a = sm((p['end'] - t) / 0.3)
        lay = L['plate']
        img.alpha_composite(alpha(lay, a), ((W - lay.width) // 2, 300))
    # заголовок «ACTION n/7» во время сути
    hd = sp['header']
    if hd['start'] <= t < hd['end']:
        a = min(sm((t - hd['start']) / 0.3), sm((hd['end'] - t) / 0.3))
        lay = L['header']
        img.alpha_composite(alpha(lay, a), ((W - lay.width) // 2, 170))
    # плашки лонга (не больше двух)
    act = [o for o in sp['pills'] if o['start'] <= t < o['end']][-2:]
    for i, o in enumerate(act):
        key = ('pill', o['text'])
        if key not in L:
            lay, _, _ = gx.pill_layer(o['text'], 960, 540, 56)
            L[key] = fit(lay, 1000)
        lay = L[key]
        a = min(sm((t - o['start']) / 0.3), sm((o['end'] - t) / 0.3))
        img.alpha_composite(alpha(lay, a), ((W - lay.width) // 2, int(300 + 112 * i + (1 - a) * -14)))
    # карточка зикра
    for o in sp['dhikr']:
        if o['start'] <= t < o['end']:
            key = ('dhikr', o['ar'])
            if key not in L:
                lay, _, _ = gx.dhikr_layer(o['ar'], o['tr'], cy=540)
                L[key] = fit(lay, 1010)
            lay = L[key]
            a = min(sm((t - o['start']) / 0.45), sm((o['end'] - t) / 0.4))
            img.alpha_composite(alpha(lay, a), ((W - lay.width) // 2, int(700 + (1 - a) * 24)))
    # печать источника
    for o in sp['stamps']:
        if o['start'] <= t < o['end']:
            key = ('stamp', tuple(o['lines']))
            if key not in L:
                L[key] = gx.medallion_layer(o['lines'], r=118)
            base = L[key]
            u = (t - o['start']) / 0.45
            s = 1.6 - 0.6 * gx.back_out(u, 2.2) if u < 1 else 1.0
            a = min(R.clamp(u * 3), sm((o['end'] - t) / 0.3))
            lay = base if abs(s - 1) < 1e-3 else base.resize((int(base.width * s), int(base.height * s)), Image.BILINEAR)
            cx, cy = 790, 640 if not any(d['start'] <= t < d['end'] for d in sp['dhikr']) else 1180
            img.alpha_composite(alpha(lay, a), (int(cx - lay.width / 2), int(cy - lay.height / 2)))
    # плашка «VIDÉO COMPLÈTE ↓»
    e = sp['endplate']
    if e['start'] <= t < e['end']:
        u = (t - e['start']) / 0.5
        s = 1.25 - 0.25 * gx.back_out(u, 2.0) if u < 1 else 1.0
        bob = 10 * np.sin(max(0.0, t - e['start'] - 0.5) * 5.0)
        lay = L['end']
        if abs(s - 1) > 1e-3:
            lay = lay.resize((int(lay.width * s), int(lay.height * s)), Image.BILINEAR)
        img.alpha_composite(alpha(lay, R.clamp(u * 2.5)), ((W - lay.width) // 2, int(640 - (lay.height - L['end'].height) / 2 + bob)))
    # субтитры
    for gi, g in enumerate(G['groups']):
        if g['start'] <= t < g['end']:
            ws = g['words']; cur = 0
            for j, w in enumerate(ws):
                if t >= w[1]:
                    cur = j
            key = ('cap', gi, cur)
            if key not in L:
                lay, _, _ = gx.caption_layer([w[0] for w in ws], cur, baseline=985, size=66)
                L[key] = fit(lay, 1020)
                if len(L) > 300:
                    for kk in [k for k in L if isinstance(k, tuple) and k[0] == 'cap'][:100]:
                        L.pop(kk)
            lay = L[key]
            img.alpha_composite(lay, ((W - lay.width) // 2, 1360))
            break
    return img.convert('RGB')


def setup(spec_path, words_path):
    global R
    import ep04_render
    R = ep04_render
    R.init(spec_path, words_path)

    def load_img(path):
        def f():
            im = Image.open(path).convert('RGB'); iw, ih = im.size
            nw = int(ih * W / H)
            key = os.path.basename(os.path.dirname(path)) if path.endswith('.jpg') else os.path.basename(path)
            x0 = int(min(max(VCX.get(key, 0.5) * iw - nw / 2, 0), iw - nw))
            return im.crop((x0, 0, x0 + nw, ih))
        return R.cache_get(('img', path), f, 12)
    R.load_img = load_img
    sp = R.G['spec']
    L.clear()
    L['grad'] = vgrad()
    L['plate'] = plate_layer(sp['plate']['text'])
    hl, _, _ = gx.pill_layer(sp['header']['text'], 960, 540, 50)
    L['header'] = hl
    L['end'] = endplate_layer()


def seg_worker(args):
    spec_path, words_path, out, i0, i1 = args
    setup(spec_path, words_path)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H),
                          '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', out],
                         stdin=subprocess.PIPE)
    for i in range(i0, i1):
        p.stdin.write(frame(i / 30).tobytes())
    p.stdin.close(); p.wait()
    return out


def render(od, workers=4, stills=None):
    import math
    from multiprocessing import Pool
    spec_path, words_path = os.path.join(od, 'spec.json'), os.path.join(od, 'words.json')
    if stills:
        setup(spec_path, words_path)
        for t in stills:
            frame(t).save(os.path.join(od, 'still_%05.2f.jpg' % t), quality=88)
        return
    total = json.load(open(spec_path))['total']
    F = int(round(total * 30)); step = math.ceil(F / workers)
    tmp = os.path.join(od, 'parts'); os.makedirs(tmp, exist_ok=True)
    jobs = [(spec_path, words_path, os.path.join(tmp, 'p%02d.mp4' % k), k * step, min(F, (k + 1) * step))
            for k in range(workers) if k * step < F]
    with Pool(len(jobs)) as pool:
        parts = pool.map(seg_worker, jobs)
    lst = os.path.join(tmp, 'list.txt')
    open(lst, 'w').writelines("file '%s'\n" % os.path.abspath(x) for x in parts)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy',
                    os.path.join(od, 'video.mp4')], check=True)


if __name__ == '__main__':
    if len(sys.argv) < 7:
        print(__doc__); sys.exit(1)
    layout, hres, hmp3, pics, clips, out = sys.argv[1:7]
    ids = [x for x in sys.argv[7:] if not x.startswith('--')] or list(SHORTS)
    for sid in ids:
        od = build(layout, hres, hmp3, pics, clips, out, sid)
        if '--layout-only' in sys.argv:
            continue
        if '--stills' in sys.argv:
            sp = json.load(open(os.path.join(od, 'spec.json')))
            render(od, stills=[0.0, 1.5, sp['plate']['end'] + 1.0, sp['total'] / 2, sp['endplate']['start'] + 1.2])
        else:
            render(od)
