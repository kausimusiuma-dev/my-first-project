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
- `ep04_long_script.json` — сценарий серии 4 (FR + RU по битам, плашки, печати, карточки зикров). `ep04_gfx.py` — графика серии 4, нарочно другая, чем в серии 3: перебивка «ACTION n/7» с латунными весами (золотое зёрнышко падает на чашу, чаша опускается), полоска из 7 зёрнышек, изумрудные плашки с золотой каймой, круглая печать с источником, карточка с арабским текстом зикра (Amiri, голос его не читает), субтитры с изумрудной подложкой текущего слова, светящиеся пылинки. `ep04_gfx.py demo OUT_DIR` рисует пробу оформления: 9,5 с видео и два кадра.
- Серия 4 собирается своими скриптами: `ep04_build.py LUMEAN_RESULT.json VOICE.mp3 PICS CLIPS OUT [--until-card N]` раскладывает картинки (порядок — `PLACE` в `ep04_pictures.py`), перебивки, плашки, печати и карточки зикров под голос, вставляет паузы в голос и пишет spec/words/voice/cues; `ep04_render.py SPEC WORDS OUT.mp4` рисует кадры (4 процесса ≈ 17 кадров/с); `sfx.py cues.json sfx.wav T` — звуки; `mix.py VIDEO VOICE SFX OUT` — сведение в два прохода до −14 LUFS. Клип короче своего места замедляется, а не замирает.
- `ep04_shorts.py LAYOUT_DIR HOOK_RESULT.json HOOK.mp3 PICS CLIPS OUT_DIR [s1..s7] [--layout-only|--stills]` — 7 Shorts серии 4 (9:16, ≈ 25 с): озвученный крючок из отдельного заказа → куски озвучки лонга (дело n) → фраза-переход «полное видео — по ссылке ниже». Картинки лонга обрезаются по вертикали по центрам `VCX`; на первом кадре крупная плашка-крючок, сверху « ACTION n/7 », в конце плашка « VIDÉO COMPLÈTE » со стрелкой. Звук: `sfx.py` + `mix.py` для каждого.
- `ep04_thumb.py` — обложка серии 4 (1920×1080) из картинки COV: текст « 3 SECONDES = UNE MONTAGNE ?! », золотая стрелка на зёрнышко, плашка « 7 ACTIONS · HADITHS AUTHENTIQUES ».
- `ep04_md_script.py VOICE_RESULT.json LAYOUT_DIR` — печатает раздел «Сценарий лонга» для `ep04-7-petites-actions.md` с точными временами из готовой раскладки.
- Крупная плашка-крючок на первом кадре лонга — `plate` в spec (рисует `ep04_gfx.plate_layer`), по правилу «крючок с первой секунды».
- Серия 5 (« Quand tout semblait perdu… 5 prophètes »), свой вид «из мрака к свету»: `ep05_long_script.json` — сценарий (FR + RU по битам, плашки, ленты-источники, арабские карточки, 5 Shorts); `ep05_pictures.py prompts OUT [ID…]` / `check` — 115 промптов картинок и порядок показа `PLACE` (U11, U12 — отдельный ночной стиль `NIGHT_STYLE`); `ep05_gfx.py demo OUT` — графика: перебивка « ISSUE n/5 » с солнцем, которое встаёт всё выше, и дорожкой из 5 огней, бирюзовые «стеклянные» плашки с коралловой линией, коралловая лента-закладка с источником, пергамент для арабского текста, частицы (дождь, искры, лепестки, брызги, пузырьки).
- `ep05_build.py LUMEAN_RESULT.json VOICE.mp3 PICS OUT [--until-card N]` — раскладка лонга под голос (заказ озвучки один: лонг + крючки Shorts; хвост уходит в `shorts_words.json`); `ep05_render.py SPEC WORDS OUT.mp4 [--workers 4] [--range A:B] [--stills T,…]` — кадры, переход «поднимающийся свет»; дальше `sfx.py` и `mix.py`, как в серии 4. Картинки сначала `prep.py pics pics1080` (пишет .jpg 1920×1080).
- `ep05_shorts.py LAYOUT_DIR VOICE.mp3 PICS OUT_DIR [s1..s5] [--layout-only|--stills]` — 5 Shorts серии 5: крючок и фраза-переход из хвоста той же озвучки → куски лонга; кусок из середины фразы начинается в субтитрах с заглавной буквы.
- `ep05_thumb.py COV.png OUT.jpg` — обложка серии 5 (« AUCUNE ISSUE ?! », янтарная стрелка к солнцу, плашка « 5 PROPHÈTES · CORAN & SUNNA »); `ep05_md_script.py LAYOUT_DIR` — раздел «Сценарий лонга» с точными временами; `ep05_md_pics.py LAYOUT_DIR SHORTS_DIR` — файл `ep05-kartinki.md`.
- Серия 6 (« Le Nouvel An : 5 mots… »), зимний вид «полночь и песочные часы»: `ep06_long_script.json` — сценарий (FR + RU по битам, плашки, ленты-источники, карточка хадиса, 4 Shorts); `ep06_pictures.py prompts OUT [ID…]` / `check` — 110 промптов и порядок `PLACE` (Медина и Иды — тёплый стиль `WARM_STYLE`); `ep06_gfx.py demo OUT [BG]` — графика поверх `ep05_gfx` (меняет палитру и перебивки): « PARTIE n/5 » с песочными часами, где песок убывает, и рядом из пяти листков календаря, заставка и конечная заставка со снегом, частица `snow`. Модуль `ep06_gfx` надо импортировать раньше `ep05_gfx`.
- `ep06_build.py LUMEAN_RESULT.json VOICE.mp3 PICS OUT` — раскладка лонга (как у серии 5, плюс вдох 0,42 с между фразами); `ep06_render.py` — рендер серии 5 с оформлением серии 6; `ep06_shorts.py LAYOUT_DIR VOICE.mp3 PICS OUT_DIR [s1..s4] [--layout-only|--stills]` — 4 Shorts (у s3 крючок начинается с « Le Prophète », `hook_from`); `ep06_thumb.py COV.png OUT.jpg` — обложка « NOUVEL AN ?! »; `ep06_md_script.py LAYOUT_DIR`, `ep06_md_pics.py LAYOUT_DIR SHORTS_DIR` — разделы для `videos/ep06-*.md`.
