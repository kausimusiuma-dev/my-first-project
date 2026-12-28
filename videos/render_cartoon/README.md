# render_cartoon — сборка роликов в стиле «мультяшный ведущий»

Берёт готовые ИИ-клипы (по 5 с) и подгоняет их под озвучку:
- `cartoon.py` — сборщик. Карта времени `map` растягивает каждый клип под свою фразу, переходы 0,5 с, медленный наезд, плашки с ключевыми словами сверху, штамп источника, субтитры по словам снизу.
- `ep03_crochet.json` — сцены, тайминги, плашки и штамп крючка серии 3.
- `ep03_crochet_cues.json` — звуки для `sfx.py` (без музыки).
- `thumb.py` — обложка: картинка + крупный текст с трещиной + плашка.

Запуск:
```
# кадры клипов: FRAMES/v1/0001.jpg ... (ffmpeg -i video-01.mp4 -q:v 2 FRAMES/v1/%04d.jpg)
python3 cartoon.py ep03_crochet.json FRAMES words.json out.mp4 --workers 4
python3 cartoon.py ep03_crochet.json FRAMES words.json stills/ --stills 1.0,6.5   # пробные кадры
python3 thumb.py cover.png obloshka.jpg "POUSSIÈRE ?" "6 ERREURS"
```
`words.json` — пословные тайминги озвучки: `[[слово, начало, конец], ...]`.
Звук: `sfx.py cues.json sfx.wav 40.6`, затем смешать с голосом (громкость эффектов 0,55, loudnorm −14 LUFS).

Картинки под фразы (серия 3):
- `ep03_words.json` — все слова озвучки с временем (крючок + остальное со сдвигом 41,6 с).
- `ep03_pictures.py` — 104 места под картинки: якорь фразы, что на картинке по-русски, промпт или повтор.
- `ep03_plan.py` — считает время каждой картинки и пишет `ep03_pictures_plan.json` и `videos/ep03-kartinki.md`.
- `ep03_long_script.json` — текст лонга по битам: FR, RU, плашки, штампы; `script_md.py ep03_long_script.json ep03_pictures_plan.json ../ep03-erreurs-effacent.md` пересобирает раздел сценария.
- В спеке `cartoon.py` сцена может быть картинкой: `{"img": "P05.png", "cut": [a, b], "zoom": [1.0, 1.08]}`; субтитры по смыслу — `"captions": {"mode": "meaning", "max_words": 7}`.
- `ep03_build.py hook SPEC.json CUES.json` — спека крючка из плана картинок (стыки посередине пауз, движение камеры чередуется).
- `lgen.py OUTDIR ID PROMPT.txt [--ref REF.png]` — одна картинка через Lumean AI (`/v1/images/generations` или `/v1/images/edits` с образцом), GPT Image 2.6, 16:9.
- `prep.py SRC DST [ID…]` — обрезает тёмные полосы, если модель их нарисовала, и приводит картинку к 1920×1080.
- `ep03_build.py long OUTDIR HOOK.mp3 LONG.mp3` — весь лонг серии 3 (10:07,8): привязывает каждый бит сценария к озвучке, вставляет паузы 1 с после штампов, перебивки 3 с с рядом из шести плиток, затемнение 1 с под рекламу и заставку 20 с; пишет `spec.json`, `cues.json`, `words_video.json`, `voice.wav`, `dua_card.png`. Дальше: `cartoon.py spec.json FINAL_DIR words_video.json video.mp4`, `sfx.py cues.json sfx.wav 607.84`, смешать и выровнять громкость двумя проходами loudnorm до −14 LUFS.
- В спеке `cartoon.py` теперь есть `stamps` (несколько штампов) и `overlays`: `tiles` (ряд плиток, плитка `turn` краснеет в момент `at`), `card` (картинка-карточка поверх кадра), `black` (затемнение).
- `ep03_shorts.py LONG_DIR OUT_DIR [short1 short2]` — Shorts 9:16 из готового лонга: куски озвучки (время по лонгу), те же картинки, плашки, штамп, субтитры короткими строками (`captions.max_chars`). Куски задаются в `SHORTS` в начале файла.
- `splice.py SPEC FRAMES_DIR WORDS VIDEO OUT A:B …` — заменить куски готового ролика заново отрисованными кадрами (границы — ключевые кадры, без перекодирования); `cartoon.py … --frames A:B` рисует только эти кадры.
- `prep.py` срезает и мягкие полосы: 40+ строк почти идеально ровного цвета у края.
- `channel_art.py BANNER.png AVATAR.png OUT_DIR` — шапка канала 2560×1440 (название с полумесяцем и подзаголовок в безопасной зоне 1546×423) и круглый значок 800×800 из картинок Lumean, плюс `preview.jpg`: как шапка видна на ТВ, компьютере и телефоне. `lgen.py` теперь принимает `--aspect 1:1`.
