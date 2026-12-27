#!/usr/bin/env python3
"""Пересобирает раздел «## Сценарий лонга …» в файле серии из JSON сценария.

usage: script_md.py SCRIPT.json SCENES_MODULE EPISODE.md
Раздел заменяется от заголовка «## Сценарий лонга» до «## Все источники».
"""
import importlib, json, os, sys


def tc(x):
    return f"{int(x // 60)}:{int(x % 60):02d}"


def build(d, desc):
    cps, pause, tr = d['chars_per_sec'], d['pause_between_beats'], d['transition_sec']
    t = 0
    out = ['## Сценарий лонга ≈ 10 минут (FR + RU, озвучено 27.12) — мультяшный мир без людей + фонарь-проводник\n',
           'Формат каждого бита: озвучка по-французски и по-русски; 🎬 — сцена (картинка и клип из `ep03-prompty-fonar.md`); '
           '🔤 — плашки сверху, их рисует код; 🔖 — штамп источника.',
           'Таймкоды — по готовой озвучке, с перебивками, паузами после штампов и затемнением, которые добавлю при сборке. '
           'Биты с пометкой 🆕 добавлены 27.12, чтобы ролик был ≈ 10 минут.\n']
    if d.get('adab'):
        out.append('Адаб в тексте и озвучке:')
        out += [f'- {a};' for a in d['adab'][:-1]] + [f"- {d['adab'][-1]}.", '']
    v = d.get('voice')
    extra = 0.0
    for p in d['parts']:
        if v and 'voice_start' in p:
            t = v['hook_sec'] + v['gap_after_hook'] + p['voice_start'] + extra
        out.append(f"### {tc(t)} — {p['title']}\n")
        for i, b in enumerate(p['beats'], 1):
            out.append(f"**Б{i}{' 🆕' if b.get('new') else ''}.**")
            out.append(f"- 🇫🇷 {b['fr']}")
            out.append(f"- 🇷🇺 {b['ru']}")
            out.append('- 🎬 ' + ' → '.join(f"{s} — {desc[s]}" for s in b['scenes']))
            if b.get('pills'):
                out.append('- 🔤 ' + ' · '.join(f"« {a} » ({r})" for a, r in b['pills']))
            if b.get('stamp'):
                out.append(f"- 🔖 « {b['stamp'][0]} » — {b['stamp'][1]}")
            if b.get('card'):
                out.append(f"- 🃏 {b['card']}")
            if b.get('note'):
                out.append(f"- ⏸ {b['note']}")
            out.append('')
            t += len(b['fr']) / cps + pause
        if v:
            extra += v['hold_after_stamp'] * sum(1 for b in p['beats'] if b.get('stamp'))
            if p['id'].startswith('e'):
                extra += v['transition_after_error']
            if p['id'] == 'pause':
                extra += v['blackout_after_pause']
            if p['id'] == 'cta':
                t = v['hook_sec'] + v['gap_after_hook'] + v['long_sec'] + extra
        if p['id'] == 'hook':
            t = 40.6
        if p['id'].startswith('e'):
            sec = int(v['transition_after_error']) if v else 2
            out.append(f'**Перебивка ({sec} с).** Короткий кусок scene-04 (гора теряет кусок) + ряд из шести плиток, '
                       'плитка этой ошибки краснеет (рисует код).\n')
            t += tr if not v else 0
        if p['id'] == 'pause' and not v:
            t += 1.0
    card = v['end_card'] if v else d.get('end_card_sec', 15)
    out.append(f"### {tc(t)} — Заставка ({int(card)} с)\n")
    out.append("- Фон scene-43 (рассвет над мечетью), фонарь. Название канала « Laisse une trace », "
               "кнопка « S'abonner » — 🇷🇺 «Подписаться».")
    out.append('- Места под конечные заставки YouTube: серия 2 и следующее видео.\n')
    t += card
    return '\n'.join(out), tc(t)


def main():
    script, mod, md = sys.argv[1:4]
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    S = importlib.import_module(mod).S
    desc = {k: v[0] for k, v in S.items()}
    desc.setdefault('scene-02', 'три огромные золотые горы из кубиков на рассвете (уже есть)')
    desc.setdefault('scene-04', 'золотые горы рассыпаются, ветер уносит пыль (уже есть)')
    d = json.load(open(script))
    sec, total = build(d, desc)
    s = open(md).read()
    a = s.index('## Сценарий лонга'); b = s.index('## Все источники')
    open(md, 'w').write(s[:a] + sec + '\n---\n\n' + s[b:])
    print('total', total)


if __name__ == '__main__':
    main()
