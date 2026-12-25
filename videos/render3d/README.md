# render3d — 3D-рендер роликов «Laisse une trace»

Код, который рисует ролики в стиле «3D-графика: слова + образы» (с серии 3).

- `ep03_crochet.html` — сцена крючка серии 3: гора из золотых кубиков, пыль, плитки, слова, субтитры. Движок three.js. Вся анимация задаётся функцией `window.render(t)`, поэтому кадры воспроизводимы.
- `r3d.js` — рендер через Playwright/Chromium (WebGL через SwiftShader).
  - превью-кадры: `node r3d.js <html> <spec.json> preview <папка> 1.5,10,20`
  - кусок видео: `node r3d.js <html> <spec.json> seg <out.mp4> 30 <кадр0> <кадр1>`
- `ep03_crochet_cues.json` — тайминги звуков (whoosh, stamp, pop, chime) для `tools/sfx.py`.

Что нужно положить рядом с html:
- `three.module.js` и `three.core.js` из пакета `three` (npm, версия 0.188).

Что нужно в spec.json:
- `{W, H, total, words}`, где `words` — пословные тайминги озвучки Lumean в виде `[слово, начало, конец]`.

Скорость: ≈ 2,3 кадра/с на поток, 4 потока параллельно — 40 с ролика рендерятся ≈ 2 минуты.
