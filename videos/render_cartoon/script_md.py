#!/usr/bin/env python3
"""Пересобирает раздел «## Сценарий лонга …» в файле серии из JSON сценария.

usage: script_md.py SCRIPT.json PICTURES_PLAN.json EPISODE.md
Раздел заменяется от заголовка «## Сценарий лонга» до «## Все источники».
"""
import json, os, sys


def tc(x):
    return f"{int(x // 60)}:{int(x % 60):02d}"


def beat_pictures(d, words, plan):
    """Для каждого бита — картинки, которые начинаются внутри него (по времени озвучки)."""
    import re
    def tts(fr):
        x = fr.replace('ﷺ', ', paix et salut sur lui,').replace(' ,', ',').replace(',,', ',')
        return re.sub(r',\s*([:.!?»])', r'\1', x)
    k, spans = 0, {}
    for p in d['parts']:
        for i, b in enumerate(p['beats']):
            n = len(tts(b['fr']).split())
            spans[(p['id'], i)] = words[k]['s']; k += n
    keys = list(spans)
    out = {}
    for j, key in enumerate(keys):
        a = spans[key]; b = spans[keys[j + 1]] if j + 1 < len(keys) else 1e9
        out[key] = [x for x in plan if x['start'] is not None and a - 0.05 <= x['start'] < b - 0.05]
    return out


def build(d, desc, pics=None):
    cps, pause, tr = d['chars_per_sec'], d['pause_between_beats'], d['transition_sec']
    t = 0
    out = ['## Сценарий лонга ≈ 10 минут (FR + RU, озвучено 27.12) — без людей, картинка под каждую фразу\n',
           'Формат каждого бита: озвучка по-французски и по-русски; 🖼 — картинки под фразы (промпты в `ep03-kartinki.md`); '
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
            if pics is not None:
                out.append('- 🖼 ' + ' → '.join(
                    f"{x['id']}" + (f" (повтор {x['reuse']})" if x['reuse'] else '') + f" — {x['ru']}"
                    for x in pics[(p['id'], i - 1)]))
            else:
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
            out.append(f'**Перебивка ({sec} с).** Картинка P02 (золотые горы рассыпаются) + ряд из шести плиток с номерами 1–6: '
                       'плитки прошлых ошибок уже красные, плитка этой ошибки краснеет и трескается (рисует код, звук удара).\n')
            t += tr if not v else 0
        if p['id'] == 'pause' and not v:
            t += 1.0
    card = v['end_card'] if v else d.get('end_card_sec', 15)
    out.append(f"### {tc(t)} — Заставка ({int(card)} с)\n")
    out.append("- Фон P104 (рассвет над мечетью). Плашки: « LAISSE UNE TRACE » — 🇷🇺 «Оставь след» (название канала), "
               "« S'ABONNER » — 🇷🇺 «Подписаться».")
    out.append('- Места под конечные заставки YouTube: серия 2 и следующее видео.\n')
    t += card
    return '\n'.join(out), tc(t)


def main():
    script, plan_path, md = sys.argv[1:4]
    here = os.path.dirname(os.path.abspath(__file__))
    d = json.load(open(script))
    plan = json.load(open(plan_path))
    words = json.load(open(os.path.join(here, 'ep03_words.json')))
    sec, total = build(d, {}, beat_pictures(d, words, plan))
    s = open(md).read()
    a = s.index('## Сценарий лонга'); b = s.index('## Все источники')
    open(md, 'w').write(s[:a] + sec + '\n---\n\n' + s[b:])
    print('total', total)


if __name__ == '__main__':
    main()
