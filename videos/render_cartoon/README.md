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

Промпты для роутера:
- `ep03_scenes.py` — описания сцен серии 3 (мир без людей + фонарь-проводник без лица).
- `make_prompts.py` — собирает из них `videos/ep03-prompty-fonar.md`: `python3 make_prompts.py ../ep03-prompty-fonar.md`.
- `ep03_long_script.json` — текст лонга ≈ 10 минут по битам: FR, RU, сцены, плашки, штампы.
