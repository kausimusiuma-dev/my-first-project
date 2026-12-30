#!/usr/bin/env python3
"""Серия 5: раздел «Сценарий лонга» для videos/ep05-*.md с точными таймингами готового ролика.
usage: ep05_md_script.py LAYOUT_DIR > section.md
Время битов — из beats.json сборки (ep05_build.py), карточки — из spec.json."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import ep05_build as B

lay = sys.argv[1]
d = json.load(open(os.path.join(HERE, 'ep05_long_script.json')))
beats = json.load(open(os.path.join(lay, 'beats.json')))
sp = json.load(open(os.path.join(lay, 'spec.json')))
SUB_RU = {'s1': '«Я побеждён…»', 's2': '«Нам достаточно Аллаха»', 's3': '«Из колодца — к власти»',
          's4': '«Со мной мой Господь»', 's5': '«Фраза со дна моря»'}
PLATE_RU = ['Огонь, который не жжёт', 'Море, которое расступается надвое', 'На дне океана']


def tc(x):
    x = max(0.0, x)
    return f"{int(x // 60)}:{int(x % 60):02d}"


parts = {p['id']: p for p in d['parts']}
cards = {c.get('part'): c for c in sp['cards'] if c['type'] == 'issue'}
blacks = [c for c in sp['cards'] if c['type'] == 'black']
title = next(c for c in sp['cards'] if c['type'] == 'title')
end = next(c for c in sp['cards'] if c['type'] == 'end')
out, cur = [], None
for bt in beats:
    p = parts[bt['part']]
    b = p['beats'][bt['i']]
    if bt['part'] != cur:
        if cur == 'hook':
            out.append(f"🎬 *{tc(title['start'])} — заставка {title['dur']:.0f} с: « 5 PROPHÈTES · 5 ISSUES » / « Quand tout semblait perdu… » — «5 пророков · 5 выходов» / «Когда всё казалось потерянным…»; солнце поднимается из-за горизонта.*\n")
        cur = bt['part']
        if cur in B.ADS_BEFORE:
            k = B.ADS_BEFORE.index(cur)
            out.append(f"⬛ *{tc(blacks[k]['start'])} — затемнение 1 с: {'первое' if k == 0 else 'второе'} место под рекламу.*\n")
        out.append(f"### {p['title']}\n")
        if cur in cards:
            c = cards[cur]
            out.append(f"🎬 *{tc(c['start'])} — перебивка {c['dur']:.1f} с: « ISSUE {c['n']}/5 · {c['title']} » / {c['sub']} — «Выход {c['n']}/5 · {SUB_RU[cur]}»; солнце встаёт выше, зажигается {c['n']}-й огонёк из пяти.*\n")
    out.append(f"**{tc(bt['start'])}–{tc(bt['end'])}**")
    out.append(f"- 🇫🇷 {b['fr']}")
    out.append(f"- 🇷🇺 {b['ru']}")
    if bt['part'] == 'hook' and bt['i'] < len(B.HOOK_PLATES):
        out.append(f"- 🔤 крупная плашка « {B.HOOK_PLATES[bt['i']].replace(chr(10), ' ')} » — «{PLATE_RU[bt['i']]}»")
    else:
        for fr, ru in b.get('pills', []):
            out.append(f"- 🔤 « {fr} » — «{ru}»")
    if b.get('card'):
        out.append(f"- 🕌 карточка на экране (голос не читает): {b['card']['ar']} — *{b['card']['tr']}*")
    if b.get('stamp'):
        out.append(f"- 🔖 « {b['stamp'][0].replace(' · traduction du sens', '')} » — «{b['stamp'][1].replace(' · перевод смысла', '')}»")
    out.append('')
out.append(f"🎬 *{tc(end['start'])} — конечная заставка {end['dur']:.0f} с: « Laisse une trace · Abonne-toi · Partage · Garde la phrase » — «Оставь след · Подпишись · Поделись · Сохрани фразу» + два окна под ролики (прошлая серия и «смотри также»).*\n")
out.append(f"**Итого {tc(sp['total'])}** (по готовой сборке).")
print('\n'.join(out))
