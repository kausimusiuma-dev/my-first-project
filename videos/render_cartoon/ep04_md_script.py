#!/usr/bin/env python3
"""Серия 4: раздел «Сценарий лонга» для videos/ep04-*.md с точными таймингами готового ролика.
usage: ep04_md_script.py VOICE_RESULT.json LAYOUT_DIR > section.md
Биты сценария ищутся в озвучке (как в ep04_build.py), время — по words.json и spec.json сборки."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import ep04_build as B

res, lay = sys.argv[1], sys.argv[2]
d = json.load(open(os.path.join(HERE, 'ep04_long_script.json')))
words = [[w['word'], w['start'], w['end']] for w in json.load(open(res))['words']]
wl = json.load(open(os.path.join(lay, 'words.json')))
sp = json.load(open(os.path.join(lay, 'spec.json')))
beats = B.align_beats(d, words)


def tc(x):
    return f"{int(x // 60)}:{int(x % 60):02d}"


cards = {c.get('part'): c for c in sp['cards'] if c['type'] == 'action'}
blacks = [c for c in sp['cards'] if c['type'] == 'black']
title = next(c for c in sp['cards'] if c['type'] == 'title')
end = next(c for c in sp['cards'] if c['type'] == 'end')
out, cur = [], None
for bt in beats:
    p = next(x for x in d['parts'] if x['id'] == bt['part'])
    if bt['part'] != cur:
        if cur == 'hook':
            out.append(f"🎬 *{tc(title['start'])} — заставка {title['dur']:.0f} с: « 7 PETITES ACTIONS QUI PÈSENT DES MONTAGNES » — «7 маленьких дел, которые весят как горы».*\n")
        cur = bt['part']
        if cur in ('a4', 'a7'):
            k = 0 if cur == 'a4' else 1
            out.append(f"⬛ *{tc(blacks[k]['start'])} — затемнение 1 с: {'первое' if k == 0 else 'второе'} место под рекламу.*\n")
        out.append(f"### {p['title']}\n")
        if cur in cards:
            c = cards[cur]
            out.append(f"🎬 *{tc(c['start'])} — перебивка {c['dur']:.1f} с: « ACTION {c['n']}/7 · {c['title'].replace(chr(10), ' ')} » — «{c.get('sub') or ''}»; золотое зёрнышко падает на чашу весов.*\n")
    b = bt['beat']
    a, e = wl[bt['w0']][1], wl[bt['w1'] - 1][2]
    out.append(f"**{tc(a)}–{tc(e)}**")
    out.append(f"- 🇫🇷 {b['fr']}")
    out.append(f"- 🇷🇺 {b['ru']}")
    for fr, ru in b.get('pills', []):
        out.append(f"- 🔤 « {fr} » — «{ru}»")
    if b.get('card'):
        out.append(f"- 🕌 карточка на экране (голос не читает): {b['card']['ar']} — *{b['card']['tr']}*")
    if b.get('stamp'):
        out.append(f"- 🔖 « {b['stamp'][0]} » — «{b['stamp'][1]}»")
    out.append('')
out.append(f"🎬 *{tc(end['start'])} — конечная заставка {end['dur']:.0f} с: « Laisse une trace · Abonne-toi · Partage · Relève le défi » — «Оставь след · Подпишись · Поделись · Прими вызов» + два окна под ролики (прошлая серия и «смотри также»).*\n")
out.append(f"**Итого {tc(sp['total'])}** (по готовой сборке).")
print('\n'.join(out))
