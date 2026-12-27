#!/usr/bin/env python3
"""Серия 3: план картинок по готовой озвучке.

usage: ep03_plan.py
Читает ep03_words.json (все слова озвучки с временем: крючок + остальное со сдвигом 41,6 с)
и ep03_pictures.py, находит начало каждой картинки по якорю, пишет:
  ep03_pictures_plan.json  — картинки с временем в «голосовом» времени;
  ../ep03-kartinki.md       — промпты для роутера (полностью развёрнутые) по партиям.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ep03_pictures import P, STYLE, COVER  # noqa: E402


def tok(s):
    return s.split()


def main():
    words = json.load(open(os.path.join(HERE, 'ep03_words.json')))
    W = [w['w'] for w in words]
    pos, plan, k = [], [], 0
    for pid, anchor, ru, prompt in P:
        if not anchor:
            pos.append(None); continue
        a = tok(anchor)
        while k <= len(W) - len(a) and W[k:k + len(a)] != a:
            k += 1
        if k > len(W) - len(a):
            raise SystemExit(f'anchor not found: {pid} {anchor!r}')
        pos.append(k); k += len(a)
    for i, (pid, anchor, ru, prompt) in enumerate(P):
        if pos[i] is None:
            continue
        j = next((pos[n] for n in range(i + 1, len(P)) if pos[n] is not None), len(W))
        ws = words[pos[i]:j]
        plan.append(dict(id=pid, start=round(ws[0]['s'], 2), end=round(ws[-1]['e'], 2),
                         text=' '.join(w['w'] for w in ws), ru=ru,
                         reuse=prompt[6:] if prompt.startswith('reuse:') else None,
                         prompt=None if prompt.startswith('reuse:') else prompt + ' ' + STYLE))
    end_card = [p for p in P if not p[1]]
    for pid, _, ru, prompt in end_card:
        plan.append(dict(id=pid, start=None, end=None, text='', ru=ru, reuse=None, prompt=prompt + ' ' + STYLE))
    json.dump(plan, open(os.path.join(HERE, 'ep03_pictures_plan.json'), 'w'), ensure_ascii=False, indent=1)
    new = [p for p in plan if p['prompt']]
    print('pictures', len(plan), 'to draw', len(new), 'reused', len(plan) - len(new))
    write_md(plan)


def tc(x):
    return f"{int(x // 60)}:{x % 60:04.1f}"


BATCHES = [('Партия 1 — крючок + обложка', 'P01', 'P08', True),
           ('Партия 2 — ошибки 1 и 2', 'P09', 'P33', False),
           ('Партия 3 — ошибка 3 и пауза под рекламу', 'P34', 'P51', False),
           ('Партия 4 — ошибки 4, 5 и 6', 'P52', 'P81', False),
           ('Партия 5 — повторение, лекарство, дуа, призыв, заставка', 'P82', 'P104', False)]


def write_md(plan):
    ids = [p['id'] for p in plan]
    L = ['# Серия 3 — картинки под озвучку (промпты)\n',
         'Решение 27.12.2026: **людей нет совсем**, рассказчик звучит только голосом (от первого лица). '
         'Мультяшный 3D-стиль, **картинка меняется под каждую смысловую фразу**, субтитры меняются по смыслу.\n',
         'Рисую я через Lumean (GPT Image 2.6, ≈ $0,002 за картинку); все 94 картинки и обложка готовы 27.12 и проверены: людей, лиц и надписей нет. '
         'Промпты здесь — чтобы было видно, что на каждой картинке, и чтобы любую можно было перерисовать.\n',
         'Если рисовать самим через роутер:',
         '- Только **картинки 16:9** (1920×1080). Клипы не нужны: оживлю код (плавное движение камеры, свет, частицы). '
         'Если захотите, для 5–10 главных моментов можно сделать клипы по 5 с, но это не обязательно.',
         '- Называйте файлы по номеру: `P03.png`, `P04.png` … `P104.png`, обложка — `cover.png`.',
         '- Фонарь везде одинаковый: первую удачную картинку с фонарём прикладывайте образцом к остальным, где он есть.',
         '- Если случайно появился человек, рука, лицо или животное — перегенерируйте.',
         '- «Повтор» — рисовать не нужно, беру уже готовую картинку.',
         '- Время — где картинка стоит в озвучке (крючок 0:00–0:40, дальше остальная часть).\n']
    new = [p for p in plan if p['prompt']]
    L.append(f'Всего мест под картинки: {len(plan)}, **нарисовать нужно {len(new)} + обложку**, остальные — повторы.\n')
    for title, a, b, cover in BATCHES:
        sel = plan[ids.index(a):ids.index(b) + 1]
        n = sum(1 for p in sel if p['prompt']) + (1 if cover else 0)
        L.append(f'\n---\n\n## {title} ({n} шт.)\n')
        for p in sel:
            when = f"{tc(p['start'])}–{tc(p['end'])}" if p['start'] is not None else 'заставка в конце'
            L.append(f"### {p['id']} · {when} — {p['ru']}\n")
            if p['text']:
                L.append(f"Фраза: « {p['text']} »\n")
            if p['reuse']:
                L.append(f"Повтор: `{p['reuse']}` — рисовать не нужно.\n")
            else:
                L += ['```', p['prompt'], '```', '']
        if cover:
            cid, cru, cpr = COVER
            L.append(f'### cover — {cru}\n')
            L += ['```', cpr + ' ' + STYLE, '```', '']
    open(os.path.join(HERE, '..', 'ep03-kartinki.md'), 'w').write('\n'.join(L) + '\n')


if __name__ == '__main__':
    main()
