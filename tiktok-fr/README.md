# TikTok FR: 2 ролика по 61+ секунде из каждой серии

Язык: французский. Имени Тимура нет: обращаемся к зрителю на «tu» («tu es…»).
Структура ролика: хук-вопрос в первые 3 секунды → признаки и правила → ответ на вопрос в самом конце → «Abonne-toi».

Голос: шаблон Lumean «Ombre v3 Justin s0.5» (`01a2712e-e2ef-738f-82fd-0423b741e4fd`), затем голос ускоряется ×1.12 (`voice-fast.wav`).

## Как сделать ролик
1. Скопировать серию в `tiktok-fr/epNNx/`: `episode/*.js *.png index.html`, `voice/*.py`, `sound/*.py`.
2. В `index.html` перед `shots-data.js` подключить `fr.js` (словарь RU→FR надписей) и `fr-core.js` (замена текста и подгонка размера).
3. В `vert.js` — безопасные зоны TikTok: заголовок top 120, кадр top 300, нижний тег скрыт.
4. `order.py`: шаблон FR и имя `tt-fr-…`; `build.py`: `FIX={'112':'cent-douze'}`.
5. Написать `script.txt` (первый кадр — две строки `=`), затем build → shotsdata → order → fetch → timing → ускорение ×1.12.
6. `node render-short.js '{"h":"ХУК<small>подзаголовок</small>","tag":"","ranges":[[0,TOTAL]]}' ../silent.mp4`
7. Музыка/sfx, сведение, проверка: длительность > 61 с, громкость около −14 LUFS.
