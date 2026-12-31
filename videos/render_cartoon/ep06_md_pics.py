#!/usr/bin/env python3
"""Серия 6: таблица картинок для videos/ep06-kartinki.md — под какую фразу, что на картинке,
где стоит в готовом лонге и в Shorts, полный промпт.
usage: ep06_md_pics.py LAYOUT_DIR SHORTS_DIR > ep06-kartinki.md"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import ep06_pictures as PIC

lay, sh = sys.argv[1], sys.argv[2]
sp = json.load(open(os.path.join(lay, 'spec.json')))


def tc(x):
    x = max(0.0, x)
    return f"{int(x // 60)}:{int(x % 60):02d}"


when = {}
for s in sp['shots']:
    when.setdefault(s['pid'], []).append(tc(s['cut'][0]))
for n in range(1, 6):
    f = os.path.join(sh, f's{n}', 'spec.json')
    if os.path.exists(f):
        for s in json.load(open(f))['shots']:
            when.setdefault(s['pid'], []).append(f'Short {n}')
first = {}
for anchor, pid in PIC.PLACE:
    first.setdefault(pid, anchor)
REDRAWN = {'A110': 'на средней двери узор вышел похожим на крест; теперь — двери с восьмиконечными звёздами',
           'A117': 'на шпиле башни с часами было навершие, похожее на крест; теперь — башня с плоским верхом',
           'B205': 'у ручек двери вышли львиные головы; теперь — простые железные кольца',
           'B211': 'вышли гербовые лилии и замок со шпилями; теперь — свиток с печатью у окна на город'}
out = ["# Серия 6 — картинки под фразы (промпты)", "",
       "Нарисовано через Lumean AI (GPT Image 2.6, 16:9, ≈ 0,0167 LUMC за картинку). К каждому промпту добавляется общий стиль:", "",
       "> " + PIC.STYLE, "",
       "Для картинок Медины и праздников (Ид) — тёплый стиль:", "",
       "> " + PIC.WARM_STYLE, "",
       "Сквозной предмет: песочные часы — « " + PIC.HOURGLASS + " ».", "",
       f"Итого для серии 6 нарисовано **{len(PIC.P) + len(REDRAWN)} картинок**: {len(PIC.P) - 1} под фразы, обложка COV и {len(REDRAWN)} перерисовки "
       "(" + '; '.join(f'{k} — {v}' for k, v in REDRAWN.items()) + "). "
       f"Всего ≈ {(len(PIC.P) + len(REDRAWN)) * 0.0167:.2f} LUMC. Проверка по адабу на листах-превью: людей, лиц, рук, животных, "
       "статуй, крестов, церквей, ёлок, алкоголя и читаемых надписей нет.", "",
       f"Столбец «В ролике» — где картинка стоит в готовом лонге ({tc(sp['total'])}) и в Shorts.", "",
       "| № | Под фразу (начало) | Что на картинке | В ролике | Промпт |", "|---|---|---|---|---|"]
for pid, ru, pr in PIC.P:
    anc = first.get(pid, 'обложка…' if pid == 'COV' else '—')
    w = ', '.join(when.get(pid, ['обложка'] if pid == 'COV' else ['—']))
    out.append(f"| {pid} | « {anc}… » | {ru} | {w} | {pr.replace('|', '/')} |")
print('\n'.join(out))
