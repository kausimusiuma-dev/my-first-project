#!/usr/bin/env python3
"""Серия 3: спека для cartoon.py из плана картинок (картинка под каждую смысловую фразу).

usage: ep03_build.py hook OUT_SPEC.json OUT_CUES.json
  hook — только крючок 0–40,6 с (время голоса = время ролика).

Картинки берутся из FRAMES_DIR как <id>.jpg (повтор — по id исходной картинки).
Стык двух картинок — посередине паузы между фразами; камера у соседних картинок
движется в разные стороны, чтобы ролик не казался слайд-шоу.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))

# движение камеры по кругу: приближение, отдаление, сдвиги
MOVES = [
    dict(zoom=[1.0, 1.1], focus=[0.5, 0.5]),
    dict(zoom=[1.12, 1.02], focus=[0.5, 0.45]),
    dict(zoom=[1.08, 1.08], focus=[[0.42, 0.5], [0.58, 0.5]]),
    dict(zoom=[1.0, 1.12], focus=[[0.5, 0.55], [0.5, 0.45]]),
    dict(zoom=[1.08, 1.08], focus=[[0.58, 0.5], [0.42, 0.5]]),
]
SPECIAL = {  # картинки, где важна точка: на неё и наезжаем
    'P07': dict(zoom=[1.0, 1.18], focus=[[0.5, 0.5], [0.8, 0.5]]),
    'P08': dict(zoom=[1.0, 1.12], focus=[[0.5, 0.5], [0.7, 0.5]]),
}


def src_id(p, plan_by_id):
    r = p['reuse']
    while r and r in plan_by_id and plan_by_id[r]['reuse']:
        r = plan_by_id[r]['reuse']
    if r == 'scene-02':
        return 'P01'
    if r == 'scene-04':
        return 'P02'
    return r or p['id']


def shots_for(plan, t_end):
    by = {p['id']: p for p in plan}
    seq = [p for p in plan if p['start'] is not None and p['start'] < t_end]
    shots = []
    for i, p in enumerate(seq):
        a = 0.0 if i == 0 else round((seq[i - 1]['end'] + p['start']) / 2, 3)
        b = t_end if i + 1 == len(seq) else round((p['end'] + seq[i + 1]['start']) / 2, 3)
        mv = SPECIAL.get(p['id'], MOVES[i % len(MOVES)])
        shots.append(dict(img=src_id(p, by) + '.jpg', cut=[a, b], id=p['id'], **mv))
    return shots


def hook(out_spec, out_cues):
    plan = json.load(open(os.path.join(HERE, 'ep03_pictures_plan.json')))
    old = json.load(open(os.path.join(HERE, 'ep03_crochet.json')))
    T = old['total']
    shots = shots_for(plan, T)
    spec = dict(W=1920, H=1080, fps=30, total=T, xfade=0.6, fade_in=0.25, fade_out=0.45,
                shots=shots, pills=old['pills'], stamp=old['stamp'],
                captions=dict(size=52, baseline=1012, mode='meaning', max_words=7, voice_window=[0, T]))
    json.dump(spec, open(out_spec, 'w'), ensure_ascii=False, indent=1)
    oc = json.load(open(os.path.join(HERE, 'ep03_crochet_cues.json')))['cues']
    # звуки клипов (карточки, плитки по одной) убираем; на стыках картинок — мягкий свист
    keep = [c for c in oc if c['type'] in ('pop', 'chime', 'stamp', 'thud', 'off', 'unlock')]
    keep += [dict(t=round(s['cut'][0] - 0.25, 2), type='whoosh', g=0.3) for s in shots[1:]]
    json.dump(dict(cues=sorted(keep, key=lambda c: c['t'])), open(out_cues, 'w'), indent=1)
    for s in shots:
        print(s['id'], s['img'], s['cut'])


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'hook':
        hook(sys.argv[2], sys.argv[3])
