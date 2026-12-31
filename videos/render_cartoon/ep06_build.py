#!/usr/bin/env python3
"""Серия 6 (Новый год, копия сборки серии 5 с другим оформлением): раскладка под голос — время картинок, перебивок «ISSUE n/5», плашек, лент-источников,
карточек с арабским текстом; голос лонга со вставленными паузами; звуки; спецификация для ep05_render.py.

Озвучка заказана одним файлом: сначала весь лонг, потом 5 крючков Shorts и фраза-переход.
Скрипт сам находит конец лонга по сценарию и пишет слова хвоста в shorts_words.json (время исходного mp3).

usage: ep05_build.py LUMEAN_RESULT.json VOICE.mp3 PICS_DIR OUT_DIR [--until-card N]
  --until-card N — проба: обрезать ролик сразу после перебивки истории N (0 — после заставки)
Пишет OUT_DIR: spec.json, words.json, voice.wav, cues.json, timeline.txt, shorts_words.json, beats.json.
"""
import json, os, subprocess, sys, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ep06_pictures as PIC
from ep04_build import norm, tts, find_anchor

SR = 48000
TITLE, CARD, HOLD, BLACK, END, BREATH = 4.0, 3.5, 0.8, 1.0, 15.0, 0.42
HOOK_PLATES = ['10… 9… 8…', 'ET NOUS ?', '5 MOTS']
CARD_FR = {  # подписи на перебивках — только по-французски
    'p1': ('CINQ MOTS', "« Il fait partie d'eux »"),
    'p2': ("D'OÙ VIENT LE 1ER JANVIER", '« Pas une date neutre »'),
    'p3': ('ALLAH VOUS A DONNÉ MIEUX', '« Deux jours meilleurs »'),
    'p4': ("IL L'AVAIT ANNONCÉ", '« Empan par empan »'),
    'p5': ('TA VRAIE ANNÉE', '« Une année de moins »'),
}
ADS_BEFORE = ('p3', 'p5')  # затемнение 1 с — место под рекламу (после пауз «2/5» и «4/5»)
MOVES = [
    dict(zoom=[1.12, 1.12], focus=[[0.5, 0.62], [0.5, 0.40]]),
    dict(zoom=[1.10, 1.10], focus=[[0.42, 0.5], [0.58, 0.5]]),
    dict(zoom=[1.16, 1.04], focus=[[0.5, 0.52], [0.5, 0.48]]),
    dict(zoom=[1.10, 1.10], focus=[[0.58, 0.5], [0.42, 0.5]]),
    dict(zoom=[1.04, 1.13], focus=[[0.5, 0.5], [0.5, 0.44]]),
]
RISE = dict(zoom=[1.14, 1.10], focus=[[0.5, 0.66], [0.5, 0.36]])
RISE_IDS = {'H05', 'I04', 'C306', 'C309', 'C313', 'E514', 'E514b', 'E517', 'K05', 'T03', 'T04'}
FX = {}
for k, ids in dict(snow='H01 H02 H03 H06 I01 A106 A112 A116 A117 K02 B201 B202 B203 B208 B212 B213 X01 X02 K05 E501 E505 E515 F01',
                   petals='C308 C310 C312').items():
    for i in ids.split():
        FX[i] = k
STOP = {'pour', 'dans', 'avec', 'tout', 'plus', 'sans', 'sont', 'cette', 'elle', 'leur', 'mais', 'comme', 'tous',
        'toute', 'meme', 'entre', 'deux', 'issue', 'une', 'des', 'les', 'leçon', 'lecon'}


def align_beats(script, words):
    """Привязка битов к словам озвучки; возвращает биты и индекс первого слова после лонга."""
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
    return out, i


def main():
    res_path, mp3, pics, out = sys.argv[1:5]
    until = int(sys.argv[sys.argv.index('--until-card') + 1]) if '--until-card' in sys.argv else None
    os.makedirs(out, exist_ok=True)
    script = json.load(open(os.path.join(HERE, 'ep06_long_script.json')))
    allw = [[w['word'], w['start'], w['end']] for w in json.load(open(res_path))['words']]
    beats, n_long = align_beats(script, allw)
    words = allw[:n_long]
    tail = allw[n_long:]
    cut_voice = (words[-1][2] + tail[0][1]) / 2 if tail else None
    json.dump(dict(words=tail, cut=cut_voice), open(os.path.join(out, 'shorts_words.json'), 'w'), ensure_ascii=False)
    print('лонг', n_long, 'слов до', round(words[-1][2], 2), 'с; хвост для Shorts', len(tail), 'слов')

    # ---- вставки (во времени голоса) ----
    ins = []

    def gap_at(k):
        a = words[k - 1][2]; b = words[k][1]
        return min(a + 0.2, (a + b) / 2)

    first_w = {}
    for bt in beats:
        first_w.setdefault(bt['part'], bt['w0'])
    hook_last = max(bt['w1'] for bt in beats if bt['part'] == 'hook')
    ins.append((gap_at(hook_last), TITLE, 'title', None))
    for pid in CARD_FR:
        t = gap_at(first_w[pid])
        if pid in ADS_BEFORE:
            ins.append((t - 0.001, BLACK, 'black', None))
        ins.append((t, CARD, 'issue', pid))
    for bt in beats:
        if bt['beat'].get('stamp') and bt['w1'] < len(words):
            ins.append((gap_at(bt['w1']) - 0.002, HOLD, 'hold', None))
        if bt['w1'] < len(words):  # вдох между фразами: голос быстрый, ролик ≈ 12 мин
            ins.append((gap_at(bt['w1']) - 0.003, BREATH, 'breath', None))
    ins.sort(key=lambda x: x[0])

    def to_out(t):
        return t + sum(d for (ti, d, _, _) in ins if ti <= t)

    # ---- карточки ----
    cards = []
    for (ti, d, kind, data) in ins:
        s = to_out(ti) - d
        if kind == 'title':
            cards.append(dict(type='title', start=s, dur=d))
        elif kind == 'black':
            cards.append(dict(type='black', start=s, dur=d))
        elif kind == 'issue':
            name, sub = CARD_FR[data]
            cards.append(dict(type='issue', n=int(data[1]), title=name, sub=sub, start=s, dur=d, part=data))
    voice_end = to_out(words[-1][2])
    total = voice_end + 0.8 + END
    cards.append(dict(type='end', start=voice_end + 0.8, dur=END))

    # ---- картинки ----
    shots, k0 = [], 0
    for mi, (anchor, pid) in enumerate(PIC.PLACE):
        k = find_anchor(words, anchor, k0); k0 = k
        st = 0.0 if not shots else to_out(words[k][1]) - 0.15
        mv = RISE if pid in RISE_IDS else MOVES[mi % len(MOVES)]
        shots.append(dict(start=st, img=os.path.join(pics, pid + '.jpg'), pid=pid, fx=FX.get(pid, 'dust'), **mv))
    for c in cards:  # кадр сразу после карточки начинается под ней, без растворения
        if c['type'] in ('issue', 'title', 'black'):
            ce = c['start'] + c['dur']
            for sh in shots:
                if c['start'] - 0.01 <= sh['start'] <= ce + 1.2:
                    sh['start'] = c['start']; sh['hard'] = True
    for i, sh in enumerate(shots):
        sh['cut'] = [sh.pop('start'), shots[i + 1]['start'] if i + 1 < len(shots) else total]

    # ---- плашки, ленты-источники, арабский текст ----
    pills, ribbons, cardsar, plates = [], [], [], []
    for bi, bt in enumerate(beats):
        b = bt['beat']
        bs = to_out(words[bt['w0']][1]); be = to_out(words[bt['w1'] - 1][2])
        nxt = to_out(words[beats[bi + 1]['w0']][1]) if bi + 1 < len(beats) else total
        hold = HOLD if b.get('stamp') else 0.0
        end = min(be + hold + 0.25, nxt - 0.05)
        if bt['part'] == 'hook' and bt['i'] < len(HOOK_PLATES):  # крупные плашки крючка вместо маленьких
            plates.append(dict(text=HOOK_PLATES[bt['i']], start=-1.0 if bt['i'] == 0 else bs - 0.15, end=nxt - 0.08))
            continue
        q = bt['w0']; prev = []
        for pi, (fr, ru) in enumerate(b.get('pills', [])):
            keys = [norm(x) for x in fr.replace('·', ' ').replace('=', ' ').replace('«', ' ').replace('»', ' ').split()
                    if len(norm(x)) >= 4 and norm(x) not in STOP]
            hit = None
            for kk in range(q, bt['w1']):
                if norm(words[kk][0]) in keys:
                    hit = kk; break
            t0 = to_out(words[hit][1]) - 0.1 if hit is not None else bs + 0.4 + 1.2 * pi
            if hit is not None:
                q = hit + 1
            if pi == 0 and fr.startswith(('ISSUE', 'PARTIE')):
                t0 = bs - 0.1
            if len(prev) >= 2:
                prev[-2]['end'] = min(prev[-2]['end'], t0)
            o = dict(text=fr, start=max(t0, bs - 0.2), end=end, row=len(prev) % 2)
            pills.append(o); prev.append(o)
        if b.get('stamp'):
            fr = b['stamp'][0]
            tk = None
            for kk in range(bt['w0'], bt['w1']):
                n = norm(words[kk][0])
                if n.startswith('rapport') or n == 'traduction':
                    tk = kk; break
            t0 = to_out(words[tk][1]) if tk is not None else bs + 0.8
            lines = [x.strip() for x in fr.split('·') if 'traduction du sens' not in x]
            ribbons.append(dict(lines=lines, start=t0, end=min(be + hold + 0.2, nxt - 0.05)))
        if b.get('card'):
            cardsar.append(dict(ar=b['card']['ar'], tr=b['card']['tr'], start=bs + 0.2, end=min(be + 0.4, nxt - 0.05)))

    pills.sort(key=lambda o: o['start'])
    for i, o in enumerate(pills):
        if o['end'] - o['start'] < 1.6:
            nx = pills[i + 1]['start'] - 0.05 if i + 1 < len(pills) else total
            o['end'] = max(o['end'], min(o['start'] + 1.8, nx))

    if until is not None:
        cut = next(c for c in cards if (c['type'] == 'title' if until == 0 else (c['type'] == 'issue' and c['n'] == until)))
        total = cut['start'] + cut['dur']
        cards = [c for c in cards if c['start'] < total]
        shots = [s for s in shots if s['cut'][0] < total]; shots[-1]['cut'][1] = total
        pills = [o for o in pills if o['start'] < total]
        ribbons = [o for o in ribbons if o['start'] < total]
        cardsar = [o for o in cardsar if o['start'] < total]

    wl = [[w, to_out(a), to_out(a) + (b - a)] for w, a, b in words if to_out(a) < total]
    json.dump(wl, open(os.path.join(out, 'words.json'), 'w'), ensure_ascii=False)
    json.dump([dict(part=bt['part'], i=bt['i'], start=to_out(words[bt['w0']][1]), end=to_out(words[bt['w1'] - 1][2]))
               for bt in beats], open(os.path.join(out, 'beats.json'), 'w'))

    # ---- голос лонга с паузами ----
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', mp3, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    v = np.frombuffer(raw, dtype=np.float32)
    if cut_voice:
        v = v[:int(cut_voice * SR)].copy()
        fade = int(0.05 * SR); v[-fade:] *= np.linspace(1, 0, fade)
    parts, last = [], 0
    for (ti, d, _, _) in ins:
        i = int(ti * SR); parts += [v[last:i], np.zeros(int(round(d * SR)), np.float32)]; last = i
    parts.append(v[last:])
    vv = np.concatenate(parts)
    n = int(total * SR)
    vv = np.pad(vv, (0, max(0, n - len(vv))))[:n]
    pcm = (np.clip(np.stack([vv, vv], 1), -1, 1) * 32767).astype('<i2')
    wf = wave.open(os.path.join(out, 'voice.wav'), 'wb'); wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes(pcm.tobytes()); wf.close()

    # ---- звуки ----
    cues = []
    for c in cards:
        if c['type'] == 'issue':
            cues += [dict(t=c['start'] + 0.05, type='whoosh', g=0.4), dict(t=c['start'] + 1.05, type='chime', g=0.5)]
        elif c['type'] in ('title', 'end'):
            cues.append(dict(t=c['start'] + 0.2, type='chime', g=0.45))
    cues += [dict(t=o['start'], type='tap', g=0.4) for o in ribbons]
    cues += [dict(t=o['start'], type='chime', g=0.26) for o in cardsar]
    cues += [dict(t=o['start'], type='pop', g=0.2) for o in pills]
    cues += [dict(t=max(0.0, o['start']), type='whoosh', g=0.25) for o in plates[1:]]
    cues = sorted([c for c in cues if c['t'] < total], key=lambda c: c['t'])
    json.dump(dict(cues=cues), open(os.path.join(out, 'cues.json'), 'w'))

    spec = dict(W=1920, H=1080, fps=30, total=round(total, 3), xfade=0.7, shots=shots, cards=cards,
                pills=pills, ribbons=ribbons, cardsar=cardsar, plates=plates, captions=dict(max_words=7, max_chars=46))
    json.dump(spec, open(os.path.join(out, 'spec.json'), 'w'), ensure_ascii=False, indent=1)

    def tc(x):
        return '%d:%05.2f' % (x // 60, x % 60)
    with open(os.path.join(out, 'timeline.txt'), 'w') as fh:
        for c in cards:
            fh.write(f"{tc(c['start'])} карточка {c['type']} {c.get('n', '')} {c['dur']} с\n")
        for s in shots:
            fh.write(f"{tc(s['cut'][0])}–{tc(s['cut'][1])} {s['pid']} {s['fx']}{' (резко)' if s.get('hard') else ''}\n")
    print('total', tc(total), 'shots', len(shots), 'cards', len(cards), 'pills', len(pills), 'ribbons', len(ribbons),
          'arabic', len(cardsar), 'plates', len(plates))
    for c in cards:
        if c['type'] in ('black', 'issue'):
            print('  ', c['type'], c.get('n', ''), tc(c['start']))


if __name__ == '__main__':
    main()
