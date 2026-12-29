#!/usr/bin/env python3
"""Серия 4: раскладка под голос — время картинок, перебивок, плашек, печатей,
карточек зикров; голос со вставленными паузами; звуки; спецификация для ep04_render.py.

usage: ep04_build.py LUMEAN_RESULT.json VOICE.mp3 PICS_DIR CLIPS_DIR OUT_DIR [--until-card N]
  --until-card N — проба: обрезать ролик сразу после перебивки дела N (0 — после заставки)
Пишет OUT_DIR: spec.json, words.json, voice.wav, cues.json, timeline.txt.
"""
import json, os, subprocess, sys, unicodedata
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ep04_pictures as PIC

SR = 48000
HOOK_PLATE = '3 SECONDES\n= UNE MONTAGNE ?'
TITLE, CARD, HOLD, BLACK, END = 4.0, 3.5, 1.0, 1.0, 15.0
CARD_TITLES = {
    'a1': ('DEUX PAROLES\nLÉGÈRES ET LOURDES', 'Два слова: лёгкие и тяжёлые'),
    'a2': ('LA LOUANGE QUI\nREMPLIT LA BALANCE', 'Хвала, которая наполняет весы'),
    'a3': ('LE TIERS\nDU CORAN', 'Треть Корана'),
    'a4': ('UN TRÉSOR\nDU PARADIS', 'Сокровище рая'),
    'a5': ('LE BON\nCARACTÈRE', 'Благой нрав'),
    'a6': ('LA ROUTE', 'Убрать помеху с дороги'),
    'a7': ('UNE MONTAGNE\nCOMME OUHOUD', 'Гора, как Ухуд'),
}
MOVES = [  # движения камеры по кругу: панорамы вбок, отъезд, подъём — не как наезды серии 3
    dict(zoom=[1.10, 1.10], focus=[[0.40, 0.5], [0.60, 0.5]]),
    dict(zoom=[1.15, 1.03], focus=[[0.5, 0.5], [0.5, 0.5]]),
    dict(zoom=[1.10, 1.10], focus=[[0.60, 0.5], [0.40, 0.5]]),
    dict(zoom=[1.10, 1.10], focus=[[0.5, 0.60], [0.5, 0.42]]),
    dict(zoom=[1.03, 1.12], focus=[[0.5, 0.5], [0.52, 0.46]]),
]
STOP = {'pour', 'dans', 'avec', 'tout', 'plus', 'sans', 'sont', 'cette', 'elle', 'leur', 'mais', 'comme', 'tous',
        'toute', 'meme', 'entre', 'deux', 'action', 'actions', 'une', 'des', 'les'}


def norm(s):
    s = unicodedata.normalize('NFKD', s.lower())
    return ''.join(c for c in s if c.isalnum())


def tts(fr):
    import re
    x = fr.replace('ﷺ', ', paix et salut sur lui,').replace(' ,', ',').replace(',,', ',')
    return re.sub(r',\s*([:.!?»])', r'\1', x)


def align_beats(script, words):
    wn = [norm(w[0]) for w in words]
    i, out = 0, []
    for p in script['parts']:
        for bi, b in enumerate(p['beats']):
            need = len(norm(tts(b['fr'])))
            j, acc = i, 0
            while j < len(words) and acc < need:
                acc += len(wn[j]); j += 1
            while j < len(words) and not wn[j]:
                j += 1
            if acc != need:
                print('  ! бит', p['id'], bi + 1, 'буквы', acc, 'из', need)
            out.append(dict(part=p['id'], i=bi, beat=b, w0=i, w1=j))
            i = j
    assert i == len(words), (i, len(words))
    return out


def find_anchor(words, anchor, k0):
    toks = [norm(x) for x in anchor.split() if norm(x)]
    wn = [norm(w[0]) for w in words]
    for k in range(k0, len(words)):
        q, m = k, 0
        while q < len(words) and m < len(toks):
            if not wn[q]:
                q += 1; continue
            if wn[q] != toks[m]:
                break
            q += 1; m += 1
        if m == len(toks):
            return k
    raise ValueError('якорь не найден: ' + anchor)


def main():
    res_path, mp3, pics, clips, out = sys.argv[1:6]
    until = int(sys.argv[sys.argv.index('--until-card') + 1]) if '--until-card' in sys.argv else None
    os.makedirs(out, exist_ok=True)
    script = json.load(open(os.path.join(HERE, 'ep04_long_script.json')))
    words = [[w['word'], w['start'], w['end']] for w in json.load(open(res_path))['words']]
    beats = align_beats(script, words)

    # ---- вставки (во времени голоса) ----
    ins = []  # (время вставки, длительность, вид, данные)

    def gap_at(k):  # момент тишины перед словом k
        a = words[k - 1][2]; b = words[k][1]
        return min(a + 0.2, (a + b) / 2)

    first_w = {}
    for bt in beats:
        first_w.setdefault(bt['part'], bt['w0'])
    hook_last = max(bt['w1'] for bt in beats if bt['part'] == 'hook')
    ins.append((gap_at(hook_last), TITLE, 'title', None))
    for pid in ('a1', 'a2', 'a3', 'a4', 'a5', 'a6', 'a7'):
        t = gap_at(first_w[pid])
        if pid in ('a4', 'a7'):  # затемнение — место под рекламу
            ins.append((t - 0.001, BLACK, 'black', None))
        ins.append((t, CARD, 'action', pid))
    for bt in beats:
        if bt['beat'].get('stamp') and bt['w1'] < len(words):
            ins.append((gap_at(bt['w1']) - 0.002, HOLD, 'hold', None))
    ins.sort(key=lambda x: x[0])

    def to_out(t):
        return t + sum(d for (ti, d, _, _) in ins if ti <= t)

    # ---- карточки ----
    cards = []
    for (ti, d, kind, data) in ins:
        s = to_out(ti) - d  # начало вставки во времени ролика
        if kind == 'title':
            cards.append(dict(type='title', start=s, dur=d))
        elif kind == 'black':
            cards.append(dict(type='black', start=s, dur=d))
        elif kind == 'action':
            n = int(data[1]); tt, sub = CARD_TITLES[data]
            cards.append(dict(type='action', n=n, title=tt, sub=sub, start=s, dur=d, part=data))
    voice_end = to_out(words[-1][2])
    total = voice_end + 0.8 + END
    cards.append(dict(type='end', start=voice_end + 0.8, dur=END))

    # ---- картинки и клипы ----
    shots, k0 = [], 0
    for mi, (anchor, src) in enumerate(PIC.PLACE):
        k = find_anchor(words, anchor, k0); k0 = k
        st = 0.0 if not shots else to_out(words[k][1]) - 0.15
        sh = dict(start=st)
        if src.startswith('clip:'):
            sh.update(clip=os.path.join(clips, src[5:]), src_fps=24, zoom=[1.0, 1.04], focus=[[0.5, 0.5], [0.5, 0.5]])
        else:
            name = src[5:] if src.startswith('file:') else src
            sh.update(img=os.path.join(pics, name + '.png'), **MOVES[mi % len(MOVES)])
        shots.append(sh)
    # кадр сразу после светлой карточки начинается под ней, без растворения
    for c in cards:
        if c['type'] in ('action', 'title', 'black'):
            ce = c['start'] + c['dur']
            for sh in shots:
                if c['start'] - 0.01 <= sh['start'] <= ce + 1.2:
                    sh['start'] = c['start']; sh['hard'] = True
    for i, sh in enumerate(shots):
        sh['cut'] = [sh.pop('start'), shots[i + 1]['start'] if i + 1 < len(shots) else total]
    for sh in shots:  # клип короче своего места — замедляем, а не замораживаем последний кадр
        if 'clip' in sh:
            n = len([f for f in os.listdir(sh['clip']) if f.endswith('.jpg')]) / sh['src_fps']
            d = sh['cut'][1] - sh['cut'][0] + 0.6
            if d > n - 0.1:
                sh['speed'] = round((n - 0.1) / d, 3)

    # ---- плашки, печати, карточки зикров ----
    pills, stamps, dhikr = [], [], []
    for bi, bt in enumerate(beats):
        b = bt['beat']
        bs = to_out(words[bt['w0']][1]); be = to_out(words[bt['w1'] - 1][2])
        nxt = to_out(words[beats[bi + 1]['w0']][1]) if bi + 1 < len(beats) else total
        hold = HOLD if b.get('stamp') else 0.0
        end = min(be + hold + 0.25, nxt - 0.05)
        q = bt['w0']; prev = []
        for pi, (fr, ru) in enumerate(b.get('pills', [])):
            keys = [norm(x) for x in fr.replace('·', ' ').replace('=', ' ').split() if len(norm(x)) >= 4 and norm(x) not in STOP]
            hit = None
            for kk in range(q, bt['w1']):
                if norm(words[kk][0]) in keys:
                    hit = kk; break
            t0 = to_out(words[hit][1]) - 0.1 if hit is not None else bs + 0.4 + 1.2 * pi
            if hit is not None:
                q = hit + 1
            if pi == 0 and fr.startswith('ACTION'):
                t0 = bs - 0.1
            if len(prev) >= 2:  # не больше двух плашек сразу
                prev[-2]['end'] = min(prev[-2]['end'], t0)
            o = dict(text=fr, start=max(t0, bs - 0.2), end=end, row=len(prev) % 2)
            pills.append(o); prev.append(o)
        if b.get('stamp'):
            fr = b['stamp'][0]
            tk = None
            for kk in range(bt['w0'], bt['w1']):
                n = norm(words[kk][0])
                if n.startswith('rapport') or n == 'traduction' or (n == 'sens' and fr.startswith('CORAN')):
                    tk = kk; break
            t0 = to_out(words[tk][1]) if tk is not None else bs + 1.0
            stamps.append(dict(lines=[x.strip() for x in fr.split('·')], start=t0, end=min(be + hold + 0.2, nxt - 0.05)))
        if b.get('card'):
            dhikr.append(dict(ar=b['card']['ar'], tr=b['card']['tr'], start=bs + 0.2, end=min(be + 0.4, nxt - 0.05)))

    # короткую плашку (ключевое слово в конце фразы) держим хотя бы 1,6 с, если не мешает следующей
    pills.sort(key=lambda o: o['start'])
    for i, o in enumerate(pills):
        if o['end'] - o['start'] < 1.6:
            nx = pills[i + 1]['start'] - 0.05 if i + 1 < len(pills) else total
            o['end'] = max(o['end'], min(o['start'] + 1.8, nx))

    # первый кадр ролика — сразу крупная плашка крючка (вместо первой маленькой плашки)
    plate = None
    if pills and pills[0]['start'] < 0.3:
        plate = dict(text=HOOK_PLATE, start=-1.0, end=shots[0]['cut'][1] - 0.1)
        pills = pills[1:]

    # ---- обрезка для пробы ----
    if until is not None:
        if until == 0:
            cut = next(c for c in cards if c['type'] == 'title'); total = cut['start'] + cut['dur']
        else:
            cut = next(c for c in cards if c['type'] == 'action' and c['n'] == until); total = cut['start'] + cut['dur']
        cards = [c for c in cards if c['start'] < total]
        shots = [s for s in shots if s['cut'][0] < total]; shots[-1]['cut'][1] = total
        pills = [o for o in pills if o['start'] < total]
        stamps = [o for o in stamps if o['start'] < total]
        dhikr = [o for o in dhikr if o['start'] < total]

    # ---- слова во времени ролика ----
    wl = [[w, to_out(a), to_out(a) + (b - a)] for w, a, b in words if to_out(a) < total]
    json.dump(wl, open(os.path.join(out, 'words.json'), 'w'), ensure_ascii=False)

    # ---- голос с паузами ----
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', mp3, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    v = np.frombuffer(raw, dtype=np.float32)
    parts, last = [], 0
    for (ti, d, _, _) in ins:
        i = int(ti * SR); parts += [v[last:i], np.zeros(int(round(d * SR)), np.float32)]; last = i
    parts.append(v[last:])
    vv = np.concatenate(parts)
    n = int(total * SR)
    vv = np.pad(vv, (0, max(0, n - len(vv))))[:n]
    pcm = (np.clip(np.stack([vv, vv], 1), -1, 1) * 32767).astype('<i2')
    import wave
    wf = wave.open(os.path.join(out, 'voice.wav'), 'wb'); wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes(pcm.tobytes()); wf.close()

    # ---- звуки ----
    cues = []
    for c in cards:
        if c['type'] == 'action':
            cues += [dict(t=c['start'], type='whoosh', g=0.45), dict(t=c['start'] + 1.15, type='ding', g=0.55)]
        elif c['type'] == 'title':
            cues.append(dict(t=c['start'] + 0.2, type='chime', g=0.5))
        elif c['type'] == 'end':
            cues.append(dict(t=c['start'] + 0.2, type='chime', g=0.4))
    cues += [dict(t=o['start'], type='stamp', g=0.5) for o in stamps]
    cues += [dict(t=o['start'], type='chime', g=0.28) for o in dhikr]
    cues += [dict(t=o['start'], type='pop', g=0.22) for o in pills]
    cues = sorted([c for c in cues if c['t'] < total], key=lambda c: c['t'])
    json.dump(dict(cues=cues), open(os.path.join(out, 'cues.json'), 'w'))

    spec = dict(W=1920, H=1080, fps=30, total=round(total, 3), xfade=0.6, shots=shots, cards=cards,
                pills=pills, stamps=stamps, dhikr=dhikr, plate=plate, captions=dict(max_words=7, max_chars=46))
    json.dump(spec, open(os.path.join(out, 'spec.json'), 'w'), ensure_ascii=False, indent=1)

    def tc(x):
        return '%d:%05.2f' % (x // 60, x % 60)
    with open(os.path.join(out, 'timeline.txt'), 'w') as fh:
        for c in cards:
            fh.write(f"{tc(c['start'])} карточка {c['type']} {c.get('n', '')} {c['dur']} с\n")
        for s in shots:
            fh.write(f"{tc(s['cut'][0])}–{tc(s['cut'][1])} {os.path.basename(s.get('img') or s.get('clip'))}{' (резко)' if s.get('hard') else ''}\n")
    print('total', tc(total), 'shots', len(shots), 'cards', len(cards), 'pills', len(pills), 'stamps', len(stamps), 'dhikr', len(dhikr))


if __name__ == '__main__':
    main()
