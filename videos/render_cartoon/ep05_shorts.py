#!/usr/bin/env python3
"""Серия 5: 5 Shorts 9:16 по ~25 с, по одному на пророка. Каждый: свой озвученный крючок (крупная плашка
с первого кадра) → суть истории из лонга (аят или хадис, лента-источник, арабский текст на пергаменте)
→ озвученный переход на лонг и плашка « VIDÉO COMPLÈTE ↓ ».

usage: ep05_shorts.py LAYOUT_DIR VOICE.mp3 PICS OUT_DIR [s1 ...] [--layout-only|--stills]
  LAYOUT_DIR — папка ep05_build.py (spec.json, words.json, voice.wav, shorts_words.json).
  VOICE.mp3 — исходная озвучка: крючки Shorts и фраза-переход лежат в её хвосте (тот же заказ).
  В OUT_DIR/<id>/: spec.json, words.json, voice.wav, cues.json, video.mp4; дальше sfx.py и mix.py.
"""
import json, os, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ep05_gfx as gx
from ep04_shorts import norm, find_seq, read_audio, fade, fit, alpha

SR = 48000
W, H = 1080, 1920
GAP = 0.22
END_TAIL = 0.55
END_FR = "Les quatre autres histoires sont dans la vidéo complète"

SHORTS = {
    's1': dict(n=1, hook=('Neuf cent cinquante ans… et presque', "ne l'a suivi."), plate='950 ANS…\nPRESQUE PERSONNE', hook_img='N10',
               core=[("Le Coran dit, traduction du sens : « Il demeura", "moins cinquante ans."),
                     ("Son sens : « Je suis vaincu.", "la victoire."),
                     ("Et la réponse est venue du ciel", "portes du ciel")]),
    's2': dict(n=2, hook=('Jeté dans un brasier', "qu'il a dite."), plate='JETÉ DANS LE FEU…\nUNE SEULE PHRASE', hook_img='B13',
               core=[("Ils ont allumé un brasier", "jeté Ibrahim."),
                     ("Son sens : « Allah nous suffit", "Rapporté par al-Boukhari."),
                     ("Et Allah a répondu", "fraîcheur salutaire.")]),
    's3': dict(n=3, hook=('Il a été jeté dans un puits', "s'est terminé."), plate='JETÉ DANS UN PUITS\nPAR SES FRÈRES', hook_img='Y07',
               core=[("Il pourrait se venger.", "vous pardonne."),
                     ("il dit : « Il m'a fait du bien", "de la prison."),
                     ("il ne parle pas du puits.", "à ses frères.")]),
    's4': dict(n=4, hook=('La mer devant.', 'Aucune issue ?'), plate='LA MER DEVANT.\nL\'ARMÉE DERRIÈRE.', hook_img='M08',
               core=[("Les compagnons de Moussa s'écrient", "être rattrapés !"),
                     ("Et Moussa répond, avec une certitude totale.", "certitude totale."),
                     ("Leur sens : « Jamais !", "me guider."),
                     ("La mer se fend", "énorme montagne.")]),
    's5': dict(n=5, hook=('Une phrase dite au fond de la mer', 'qui la dit.'), plate='UNE PHRASE\nAU FOND DE LA MER', hook_img='H03',
               core=[("Pas de divinité à part Toi.", "des injustes."),
                     ("Nous l'exauçâmes et le sauvâmes", "sauvons les croyants."),
                     ("Toi aussi.", "Toi aussi.")]),
}
END_IMG = 'T05'
VCX = {}  # центр вертикального кадра по ширине картинки (0..1), если главное не в середине
EP_TITLE = 'Quand tout semblait perdu… 5 prophètes'


def build(layout, voice_mp3, pics, out_dir, sid):
    cfg = SHORTS[sid]
    sp = json.load(open(os.path.join(layout, 'spec.json')))
    lw = json.load(open(os.path.join(layout, 'words.json')))
    lv = read_audio(os.path.join(layout, 'voice.wav'))
    hw = json.load(open(os.path.join(layout, 'shorts_words.json')))['words']
    hv = read_audio(voice_mp3)

    def cut_pts(words, i0, i1):
        a = words[i0][1]; b = words[i1][2]
        p = i0 - 1
        while p > 0 and not norm(words[p][0]):
            p -= 1
        q = i1 + 1
        while q < len(words) and not norm(words[q][0]):
            q += 1
        pa = words[p][2] if i0 > 0 else a - 0.3
        nb = words[q][1] if q < len(words) else b + 0.4
        return max(pa + 0.03, a - 0.08), min(nb - 0.03, b + 0.14)

    segs = []
    i0, _ = find_seq(hw, cfg['hook'][0], 0)
    _, j = find_seq(hw, cfg['hook'][1], i0)
    a, b = cut_pts(hw, i0, j)
    segs.append(dict(kind='hook', src='hook', a=a, b=b, words=hw[i0:j + 1]))
    k = 0
    for fa, fb in cfg['core']:
        s0, _ = find_seq(lw, fa, k)
        _, s1 = find_seq(lw, fb, s0)
        k = s1 + 1
        a, b = cut_pts(lw, s0, s1)
        ws = [list(w) for w in lw[s0:s1 + 1]]
        ws[0][0] = ws[0][0][:1].upper() + ws[0][0][1:]  # кусок из середины фразы — с заглавной буквы в субтитрах
        segs.append(dict(kind='core', src='long', a=a, b=b, words=ws))
    e0, _ = find_seq(hw, END_FR, 0)
    e1 = len(hw) - 1
    a, b = cut_pts(hw, e0, e1)
    segs.append(dict(kind='end', src='hook', a=a, b=b, words=hw[e0:e1 + 1]))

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

    def shot_of(pid, fx='dust'):
        return dict(img=os.path.join(pics, pid + '.jpg'), pid=pid, fx=fx, zoom=[1.04, 1.16], focus=[[0.5, 0.56], [0.5, 0.44]])

    shots = []
    es = segs[-1]
    shots.append(dict(shot_of(cfg['hook_img'], 'dust'), cut=[0.0, segs[1]['o'] - GAP / 2]))
    for s in segs[1:-1]:
        for x in sp['shots']:
            x0, x1 = max(s['a'], x['cut'][0]), min(s['b'], x['cut'][1])
            if x1 - x0 > 0.05:
                y = {kk: v for kk, v in x.items() if kk not in ('cut', 'hard')}
                shots.append(dict(y, cut=[m(s, x0), m(s, x1)]))
    shots.append(dict(shot_of(END_IMG), cut=[es['o'] - GAP / 2, total]))
    for i in range(1, len(shots)):
        shots[i]['cut'][0] = shots[i - 1]['cut'][1]
    merged = []
    for s in shots:
        if merged and (s['cut'][1] - s['cut'][0] < 0.8 or s['img'] == merged[-1]['img']):
            merged[-1]['cut'][1] = s['cut'][1]
        else:
            merged.append(s)

    def remap(lst):
        res = []
        for o in lst:
            for s in segs[1:-1]:
                x0, x1 = max(s['a'], o['start']), min(s['b'] + 0.25, o['end'])
                if x1 - x0 > 0.3:
                    res.append(dict(o, start=m(s, x0), end=m(s, x1)))
        out = []
        for o in sorted(res, key=lambda o: o['start']):
            key = o.get('text') or o.get('ar') or tuple(o.get('lines', []))
            if out and (out[-1].get('text') or out[-1].get('ar') or tuple(out[-1].get('lines', []))) == key \
                    and o['start'] - out[-1]['end'] < 0.8:
                out[-1]['end'] = max(out[-1]['end'], o['end'])
            else:
                out.append(o)
        return out
    pills = [o for o in remap(sp.get('pills', [])) if not o['text'].startswith('ISSUE')]
    ribbons = remap(sp.get('ribbons', []))
    cardsar = remap(sp.get('cardsar', []))
    core0, core1 = segs[1]['o'], es['o'] - GAP / 2
    spec = dict(W=W, H=H, fps=30, total=total, xfade=0.5, shots=merged, cards=[],
                pills=pills, ribbons=ribbons, cardsar=cardsar,
                plate=dict(text=cfg['plate'], start=0.0, end=core0 - 0.1),
                header=dict(text='ISSUE %d/5' % cfg['n'], start=core0 - 0.1, end=core1),
                endplate=dict(start=es['o'] - 0.05, end=total),
                captions=dict(max_words=5, max_chars=22))
    json.dump(spec, open(os.path.join(od, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
    cues = [dict(t=0.02, type='whoosh', g=0.4), dict(t=core0 - 0.1, type='chime', g=0.4),
            dict(t=es['o'] - 0.05, type='whoosh', g=0.4), dict(t=es['o'] + 0.35, type='chime', g=0.45)]
    cues += [dict(t=o['start'], type='tap', g=0.4) for o in ribbons]
    cues += [dict(t=o['start'], type='chime', g=0.26) for o in cardsar]
    cues += [dict(t=o['start'], type='pop', g=0.2) for o in pills]
    json.dump(dict(cues=sorted(cues, key=lambda c: c['t'])), open(os.path.join(od, 'cues.json'), 'w'))
    print(sid, 'total %.2f' % total, 'shots', len(merged), 'pills', len(pills), 'ribbons', len(ribbons), 'arabic', len(cardsar),
          '| hook %.2f core %.2f end %.2f' % (segs[0]['b'] - segs[0]['a'], sum(s['b'] - s['a'] for s in segs[1:-1]), es['b'] - es['a']))
    return od


# ---------------- кадры ----------------
R = None
L = {}


def endplate_layer():
    lay = gx.plate_layer('VIDÉO COMPLÈTE', 96)
    sub = gx.font('Inter-SemiBoldItalic.otf', 40)
    arr = Image.new('RGBA', (200, 200), (0, 0, 0, 0))
    d = ImageDraw.Draw(arr)
    d.ellipse((10, 10, 190, 190), fill=gx.AMBER + (255,), outline=gx.CREAM + (255,), width=6)
    d.polygon([(60, 80), (140, 80), (100, 145)], fill=gx.TEAL_D + (255,))
    d.rectangle((88, 45, 112, 85), fill=gx.TEAL_D + (255,))
    tw = int(sub.getlength(EP_TITLE)) + 40
    out = Image.new('RGBA', (max(lay.width, 200, tw), lay.height + 300), (0, 0, 0, 0))
    out.alpha_composite(lay, ((out.width - lay.width) // 2, 0))
    d2 = ImageDraw.Draw(out)
    d2.text((out.width / 2, lay.height + 18), EP_TITLE, font=sub, fill=gx.AMBER_L + (255,), anchor='mt',
            stroke_width=3, stroke_fill=(6, 20, 30, 255))
    out.alpha_composite(arr, ((out.width - 200) // 2, lay.height + 90))
    return out


def vgrad():
    m = Image.new('L', (1, H))
    for y in range(H):
        top = max(0.0, 1 - y / 520) ** 1.8 * 120
        bot = max(0.0, (y - 1120) / 800) ** 1.5 * 170
        m.putpixel((0, y), int(min(200, top + bot)))
    g = Image.new('RGBA', (W, H), (4, 18, 28, 255)); g.putalpha(m.resize((W, H)))
    return g


def frame(t):
    G = R.G; sp = G['spec']
    img = R.background(t)
    img.alpha_composite(L['grad'])
    sm = R.smooth
    p = sp['plate']
    if p['start'] <= t < p['end']:
        a = sm((p['end'] - t) / 0.3)
        lay = L['plate']
        img.alpha_composite(alpha(lay, a), ((W - lay.width) // 2, 300))
    hd = sp['header']
    if hd['start'] <= t < hd['end']:
        a = min(sm((t - hd['start']) / 0.3), sm((hd['end'] - t) / 0.3))
        lay = L['header']
        img.alpha_composite(alpha(lay, a), ((W - lay.width) // 2, 170))
    act = [o for o in sp['pills'] if o['start'] <= t < o['end']][-2:]
    for i, o in enumerate(act):
        key = ('pill', o['text'])
        if key not in L:
            lay, _, _ = gx.pill_layer(o['text'], 960, 540, 56)
            L[key] = fit(lay, 1010)
        lay = L[key]
        a = min(sm((t - o['start']) / 0.3), sm((o['end'] - t) / 0.3))
        img.alpha_composite(alpha(lay, a), ((W - lay.width) // 2, int(560 + 112 * i + (1 - a) * -14)))
    for o in sp['cardsar']:
        if o['start'] <= t < o['end']:
            key = ('ar', o['ar'])
            if key not in L:
                lay, _, _ = gx.parchment_layer(o['ar'], o['tr'], cy=540)
                L[key] = fit(lay, 1010)
            lay = L[key]
            a = min(sm((t - o['start']) / 0.45), sm((o['end'] - t) / 0.4))
            img.alpha_composite(alpha(lay, a), ((W - lay.width) // 2, int(820 + (1 - a) * 24)))
    for o in sp['ribbons']:
        if o['start'] <= t < o['end']:
            key = ('rib', tuple(o['lines']))
            if key not in L:
                L[key] = gx.ribbon_layer(o['lines'])
            lay = L[key]
            k = min(gx.back_out(R.clamp((t - o['start']) / 0.5), 1.2), sm((o['end'] - t) / 0.35))
            img.alpha_composite(lay, (W - lay.width - 14, int(-lay.height * (1 - k)) - 6))
    e = sp['endplate']
    if e['start'] <= t < e['end']:
        u = (t - e['start']) / 0.5
        s = 1.25 - 0.25 * gx.back_out(u, 2.0) if u < 1 else 1.0
        bob = 10 * np.sin(max(0.0, t - e['start'] - 0.5) * 5.0)
        lay = L['end']
        if abs(s - 1) > 1e-3:
            lay = lay.resize((int(lay.width * s), int(lay.height * s)), Image.BILINEAR)
        img.alpha_composite(alpha(lay, R.clamp(u * 2.5)), ((W - lay.width) // 2, int(600 - (lay.height - L['end'].height) / 2 + bob)))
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
    import ep05_render
    R = ep05_render
    R.init(spec_path, words_path)

    def load_img(path):
        def f():
            im = Image.open(path).convert('RGB'); iw, ih = im.size
            nw = int(ih * W / H)
            x0 = int(min(max(VCX.get(os.path.basename(path)[:-4], 0.5) * iw - nw / 2, 0), iw - nw))
            return im.crop((x0, 0, x0 + nw, ih))
        return R.cache_get(('img', path), f, 12)
    R.load_img = load_img
    sp = R.G['spec']
    L.clear()
    L['grad'] = vgrad()
    L['plate'] = gx.plate_layer(sp['plate']['text'], 88)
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
    if len(sys.argv) < 5:
        print(__doc__); sys.exit(1)
    layout, vmp3, pics, out = sys.argv[1:5]
    ids = [x for x in sys.argv[5:] if not x.startswith('--')] or list(SHORTS)
    for sid in ids:
        od = build(layout, vmp3, pics, out, sid)
        if '--layout-only' in sys.argv:
            continue
        if '--stills' in sys.argv:
            sp = json.load(open(os.path.join(od, 'spec.json')))
            render(od, stills=[0.0, 1.5, sp['plate']['end'] + 1.0, sp['total'] / 2, sp['endplate']['start'] + 1.2])
        else:
            render(od)
