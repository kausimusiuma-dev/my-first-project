#!/usr/bin/env python3
"""Серия 3: Shorts 9:16 из готового лонга — куски озвучки, те же картинки (вертикальный кадр из середины),
плашки, штамп источника и субтитры по смыслу. Новая озвучка не нужна.

usage: ep03_shorts.py LONG_DIR OUT_DIR [short1 short2 ...]
  LONG_DIR — то, что написал `ep03_build.py long`: spec.json, words_video.json, voice.wav.
  В OUT_DIR/<id>/: spec.json, words.json, voice.wav, cues.json. Дальше cartoon.py, sfx.py и смешивание.
Время кусков — по ролику-лонгу (секунды), куски идут в заданном порядке.
"""
import json, os, sys, wave

HERE = os.path.dirname(os.path.abspath(__file__))
GAP = 0.25  # тишина между кусками

SHORTS = {
    'short1': dict(
        title="JUGER À LA PLACE D'ALLAH ?",
        # «Lui, il ne changera jamais.» «Elle, Allah ne la guidera pas.» → хадис → «Mais la miséricorde…»
        segs=[(382.40, 387.40), (349.80, 365.95), (389.12, 396.35)],
        pills=[(357.36, '« JE LUI AI PARDONNÉ »', 'g'), (364.40, '« J\'AI ANNULÉ TES ŒUVRES »', 'r'),
               (389.42, "LA MISÉRICORDE D'ALLAH", 'w')],
        stamp=(357.36, 'HADITH AUTHENTIQUE', 'Sahih Muslim n°2621', ''),
        drop_pills=('« IL NE SERA PAS PARDONNÉ »', "LA MISÉRICORDE D'ALLAH"),
    ),
    'short2': dict(
        title='DES MONTAGNES… EN POUSSIÈRE',
        # «Imagine… grandes comme des montagnes.» → хадис Ибн Маджи 4245 → «Devant les gens : parfait… Sauf Allah.»
        segs=[(0.00, 5.95), (408.90, 423.95), (451.25, None)],
        pills=[],
        stamp=None,
        drop_pills=(),
    ),
}
END_PILL = 'VIDÉO COMPLÈTE SUR LA CHAÎNE'


def build(long_dir, out_dir, sid):
    import numpy as np
    sys.path.insert(0, HERE)
    import cartoon
    cartoon.G['fonts'] = {}
    cfg = SHORTS[sid]
    sp = json.load(open(os.path.join(long_dir, 'spec.json')))
    words = json.load(open(os.path.join(long_dir, 'words_video.json')))
    segs = []
    for a, b in cfg['segs']:
        if b is None:  # до конца фразы «Sauf Allah.»
            k = next(i for i, w in enumerate(words) if w[1] >= a and w[0].startswith('Allah.'))
            b = words[k][2] + 0.3
        segs.append((a, b))
    offs, t = [], 0.0
    for a, b in segs:
        offs.append(t); t += (b - a) + GAP
    total = round(t - GAP + 0.5, 2)

    def m(x):  # время лонга → время шортса (None, если вне кусков)
        for (a, b), o in zip(segs, offs):
            if a - 1e-6 <= x <= b + 1e-6:
                return round(o + x - a, 3)
        return None

    # картинки
    shots = []
    for (a, b), o in zip(segs, offs):
        for s in sp['shots']:
            x0, x1 = max(a, s['cut'][0]), min(b, s['cut'][1])
            if x1 - x0 > 0.05:
                shots.append(dict(s, cut=[round(o + x0 - a, 3), round(o + x1 - a, 3)]))
    for i in range(1, len(shots)):  # стыкуем встык, включая паузы между кусками
        shots[i]['cut'][0] = shots[i - 1]['cut'][1]
    shots[-1]['cut'][1] = total
    merged = []
    for s in shots:  # слишком короткие кусочки картинок отдаём соседу
        if merged and (s['cut'][1] - s['cut'][0] < 0.7 or s['img'] == merged[-1]['img']):
            merged[-1]['cut'][1] = s['cut'][1]
        else:
            merged.append(s)
    if len(merged) > 1 and merged[0]['cut'][1] - merged[0]['cut'][0] < 0.7:
        merged[1]['cut'][0] = 0.0; merged.pop(0)

    # плашки: название сверху всё время, плашки лонга по ходу, в конце — «видео целиком на канале»
    cues = []
    pills = [dict(t=[0.0, total], text=cfg['title'], x=540, anchor='C', y=150, size=52, style='g')]
    items = []
    for p in sp['pills']:
        if p['text'] in cfg['drop_pills']:
            continue
        a = m(p['t'][0])
        if a is not None:
            b = m(p['t'][1])
            seg_end = next(o + (y - x) for (x, y), o in zip(segs, offs) if x - 1e-6 <= p['t'][0] <= y + 1e-6)
            items.append((a, min(b if b is not None else seg_end, seg_end), p['text'], p.get('style', 'w')))
    for x, txt, st in cfg['pills']:
        a = m(x); seg_end = next(o + (y - xx) for (xx, y), o in zip(segs, offs) if xx <= x <= y)
        items.append((a, min(a + 4.5, seg_end), txt, st))
    items.append((total - 3.4, total, END_PILL, 'w'))
    items.sort()
    rows = []  # строки ниже названия: занята до какого времени
    for a, b, txt, st in items:
        r = next((i for i, until in enumerate(rows) if until <= a), None)
        if r is None:
            r = len(rows); rows.append(0)
        rows[r] = b + 0.05
        size = 50 if len(txt) > 22 else 56
        y = 1130 if txt == END_PILL else 300 + r * 104
        pills.append(dict(t=[round(a, 2), round(b, 2)], text=txt, x=540, anchor='C', y=y, size=size, style=st))
        cues.append(dict(t=round(a, 2), type='pop', g=0.28))

    # штамп
    stamps = []
    for st in sp['stamps']:
        a = m(st['t'][0])
        if a is not None:
            stamps.append(dict(st, t=[a, round(min(a + 4.5, total - 0.3), 2)], center=[540, 760]))
    if cfg['stamp']:
        x, l1, l2, l3 = cfg['stamp']; a = m(x)
        stamps.append(dict(t=[a, round(a + 4.5, 2)], center=[540, 760], angle=-6, line1=l1, line2=l2, line3=l3))
    for st in stamps:
        cues.append(dict(t=round(st['t'][0] + 0.05, 2), type='stamp', g=0.6))
    cues += [dict(t=round(s['cut'][0] - 0.2, 2), type='whoosh', g=0.22) for s in merged[1:]]
    cues.append(dict(t=round(total - 3.4, 2), type='chime', g=0.3))

    # субтитры: слова кусков; открывающая « прямо перед куском — тоже его (иначе останется одна »)
    wl = []
    for k, (w, a, b) in enumerate(words):
        ma, mb = m(a), m(b)
        if ma is None and w.strip() == '«' and k + 1 < len(words):
            ma = mb = m(words[k + 1][1] - 0.01)
        if ma is not None and mb is not None:
            wl.append([w, ma, mb])
    wl.sort(key=lambda x: x[1])  # куски идут не в порядке лонга

    spec = dict(W=1080, H=1920, fps=30, total=total, xfade=0.45, fade_in=0.0, fade_out=0.0,
                shots=merged, pills=pills, stamps=stamps,
                captions=dict(size=58, baseline=1330, mode='meaning', max_words=5, max_chars=28))
    od = os.path.join(out_dir, sid); os.makedirs(od, exist_ok=True)
    json.dump(spec, open(os.path.join(od, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
    json.dump(wl, open(os.path.join(od, 'words.json'), 'w'), ensure_ascii=False)
    json.dump(dict(cues=sorted(cues, key=lambda c: c['t'])), open(os.path.join(od, 'cues.json'), 'w'), indent=1)

    # голос: куски с короткими затуханиями на краях
    with wave.open(os.path.join(long_dir, 'voice.wav')) as f:
        SR = f.getframerate(); v = np.frombuffer(f.readframes(f.getnframes()), dtype='<i2').astype(np.float32)
    buf = np.zeros(int(total * SR) + 1, dtype=np.float32)
    for (a, b), o in zip(segs, offs):
        seg = v[int(a * SR):int(b * SR)].copy()
        n = int(0.012 * SR); seg[:n] *= np.linspace(0, 1, n); seg[-n:] *= np.linspace(1, 0, n)
        buf[int(o * SR):int(o * SR) + len(seg)] += seg
    with wave.open(os.path.join(od, 'voice.wav'), 'wb') as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR)
        f.writeframes(np.clip(buf, -32768, 32767).astype('<i2').tobytes())
    print(sid, 'total %.2f s' % total, 'shots', [s['id'] for s in merged], 'pills', len(pills), 'stamps', len(stamps))
    return total


if __name__ == '__main__':
    for sid in sys.argv[3:] or list(SHORTS):
        build(sys.argv[1], sys.argv[2], sid)
