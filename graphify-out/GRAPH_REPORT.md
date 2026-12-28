# Graph Report - my-first-project  (2026-12-28)

## Corpus Check
- 30 files · ~81,975 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 345 nodes · 460 edges · 19 communities (14 shown, 5 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS · INFERRED: 1 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `a89fd956`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Серия 2 — длинное видео в новом стиле: картинки + субтитры
- ep03_build.py
- 8 Shorts + 8 TikTok
- Партия 4 — ошибки 4, 5 и 6 (28 шт.)
- r3d.js
- Партия 2 — ошибки 1 и 2 (25 шт.)
- Серия 2 — «7 уведомлений, которые придут в твою могилу» (длинное видео + 8 Shorts)
- Партия 5 — повторение, лекарство, дуа, призыв, заставка (17 шт.)
- Сценарий лонга ≈ 10 минут (FR + RU, озвучено 27.12) — мультяшный мир без людей + фонарь-проводник
- CLAUDE.md
- .claude/CLAUDE.md
- README.md
- render3d/README.md
- cartoon.py
- json
- render_cartoon/README.md
- Партия 3 — ошибка 3 и пауза под рекламу (18 шт.)
- caption_groups_meaning
- os

## God Nodes (most connected - your core abstractions)
1. `Партия 4 — ошибки 4, 5 и 6 (28 шт.)` - 31 edges
2. `Партия 2 — ошибки 1 и 2 (25 шт.)` - 26 edges
3. `Партия 5 — повторение, лекарство, дуа, призыв, заставка (17 шт.)` - 24 edges
4. `Партия 3 — ошибка 3 и пауза под рекламу (18 шт.)` - 19 edges
5. `Серия 2 — длинное видео в новом стиле: картинки + субтитры` - 15 edges
6. `Сценарий лонга ≈ 10 минут (FR + RU, озвучено 27.12) — без людей, картинка под каждую фразу` - 14 edges
7. `Длинное видео — сценарий` - 14 edges
8. `Серия 3 — «6 ошибок, которые стирают твои благие дела»` - 12 edges
9. `long()` - 12 edges
10. `Серия 2 — «7 уведомлений, которые придут в твою могилу» (длинное видео + 8 Shorts)` - 12 edges

## Surprising Connections (you probably didn't know these)
- `init()` --calls--> `json`  [EXTRACTED]
  videos/render_cartoon/cartoon.py →   _Bridges community 13 → community 14_
- `init()` --calls--> `os`  [EXTRACTED]
  videos/render_cartoon/cartoon.py →   _Bridges community 13 → community 19_
- `init()` --calls--> `caption_groups_meaning()`  [EXTRACTED]
  videos/render_cartoon/cartoon.py → videos/render_cartoon/cartoon.py  _Bridges community 13 → community 17_
- `decode()` --calls--> `subprocess`  [EXTRACTED]
  videos/render_cartoon/ep03_build.py →   _Bridges community 1 → community 13_
- `hook()` --calls--> `json`  [EXTRACTED]
  videos/render_cartoon/ep03_build.py →   _Bridges community 1 → community 14_

## Import Cycles
- None detected.

## Communities (19 total, 5 thin omitted)

### Community 0 - "Серия 2 — длинное видео в новом стиле: картинки + субтитры"
Cohesion: 0.07
Nodes (23): Версия TikTok (62 с) — озвучка, Версия YouTube Shorts (27 с) — озвучка, Превью (обложка), Серия 1 — «Три уведомления» (Trois notifications), Текст на экране (обе версии), Тексты для публикации, 0:00 — Крючок, 0:25 — Хадис о семи делах (+15 more)

### Community 1 - "ep03_build.py"
Cohesion: 0.20
Nodes (9): align_beats(), decode(), hook(), long(), make_dua_card(), norm(), sentence_end(), shots_for() (+1 more)

### Community 2 - "8 Shorts + 8 TikTok"
Cohesion: 0.22
Nodes (9): 8 Shorts + 8 TikTok, Short 1/8 — знание 📚, Short 2/8 — праведный ребёнок 🤲, Short 3/8 — Коран в наследство 📖, Short 4/8 — мечеть 🕌, Short 5/8 — дом для путника 🏠, Short 6/8 — вода 💧, Short 7/8 — милостыня при жизни 🪙 (+1 more)

### Community 3 - "Партия 4 — ошибки 4, 5 и 6 (28 шт.)"
Cohesion: 0.06
Nodes (31): P52 · 4:44.6–4:48.0 — пустыня под вечер, солнечные часы с длинной тенью, мечеть на горизонте, P53 · 4:48.5–4:57.6 — золотая гора из кубиков растворяется в песок в оранжевом свете, P54 · 4:58.4–5:01.6 — огромные песочные часы: золотые кубики падают и исчезают, P55 · 5:01.8–5:09.4 — уютный дом на закате: окна гаснут одно за другим, вещи становятся прозрачными — потеря семьи и имущества, P56 · 5:10.0–5:15.1 — стол: ноутбук, тетради, пакет с покупками, часы на стене показывают около четырёх — суета, P57 · 5:15.2–5:17.7 — рядом с заваленным столом лучом солнца освещён свёрнутый молитвенный коврик — испытание, P58 · 5:18.4–5:20.4 — латунный будильник звенит на столе, фонарь рядом ярко светится, P59 · 5:20.5–5:23.5 — весы: маленький кубик против горы кубиков (+23 more)

### Community 4 - "r3d.js"
Cohesion: 0.22
Nodes (4): { chromium }, fs, path, {spawn}

### Community 5 - "Партия 2 — ошибки 1 и 2 (25 шт.)"
Cohesion: 0.08
Nodes (26): P09 · 0:41.6–0:46.6 — золотой кубик на пьедестале под прожектором, вокруг объективы камер и телефоны, P10 · 0:47.1–0:54.0 — старый свиток на столе, чернильница, свеча — передача хадиса, P11 · 0:54.4–1:02.6 — золотой кубик раскалывается: чистая золотая половина улетает в свет, серая остаётся одна, P12 · 1:03.5–1:11.7 — тёмный зал, три пустых каменных пьедестала под прожекторами — суд, P13 · 1:11.9–1:17.5 — на пьедесталах: круглый щит с мечом и открытая книга с пером — светятся, P14 · 1:17.8–1:24.6 — третий пьедестал: груда золотых монет — все три предмета гордо сияют, P15 · 1:24.8–1:28.2 — свет становится холодным, три предмета трескаются, золото гаснет, P16 · 1:28.8–1:34.0 — пустая сцена: падает конфетти, вспышки камер — похвалу он уже получил (+18 more)

### Community 6 - "Серия 2 — «7 уведомлений, которые придут в твою могилу» (длинное видео + 8 Shorts)"
Cohesion: 0.06
Nodes (32): 0:00 — Крючок, 0:25 — Хадис о семи делах, 1:02 — Уведомление 1/7 — знание 📚, 1:42 — Уведомление 2/7 — праведный ребёнок 🤲, 2:27 — Уведомление 3/7 — Коран в наследство 📖, 3:15 — Короткий призыв подписаться, 3:22 — Уведомление 4/7 — мечеть 🕌, 4:08 — Уведомление 5/7 — дом для путника 🏠 (+24 more)

### Community 7 - "Партия 5 — повторение, лекарство, дуа, призыв, заставка (17 шт.)"
Cohesion: 0.08
Nodes (24): P100 · 8:39.9–8:43.0 — гладкий чёрный камень ночью, по нему едва заметная цепочка крошечных точек, P101 · 8:43.4–8:56.4 — пустая карточка из пергамента с золотой орнаментальной рамкой (текст дуа впишет код), P102 · 8:58.1–9:03.7 — шесть плиток в ряд, фонарь опускается к низу кадра, искры летят вниз — «напиши номер», P103 · 9:04.1–9:11.2 — светящаяся книга: золотые нити света тянутся от неё к множеству домов в долине, P104 · заставка в конце — ЗАСТАВКА: рассвет над куполами и минаретами (код добавит название канала и кнопку), P82 · 7:18.6–7:21.8 — повтор P09 — ошибка 1, P83 · 7:22.1–7:24.0 — повтор P23 — ошибка 2, P84 · 7:24.2–7:26.9 — повтор P34 — ошибка 3 (+16 more)

### Community 8 - "Сценарий лонга ≈ 10 минут (FR + RU, озвучено 27.12) — мультяшный мир без людей + фонарь-проводник"
Cohesion: 0.07
Nodes (27): 0:00 — Крючок · ✅ озвучен и собран (40,6 с), 0:42 — Ошибка 1/6 — показуха (рия), 2:13 — Ошибка 2/6 — попрекать тем, что дал, 3:11 — Ошибка 3/6 — банкрот (язык и несправедливость), 4:48 — Пауза — место для рекламы в середине, 5:01 — Ошибка 4/6 — пропускать намаз аср, 5:47 — Ошибка 5/6 — решать за Аллаха, кого Он не простит, 6:41 — Ошибка 6/6 — грехи наедине (+19 more)

### Community 13 - "cartoon.py"
Cohesion: 0.13
Nodes (29): alpha_mul(), back(), background(), black_level(), bottom_gradient(), caption_groups(), clamp(), draw_caption() (+21 more)

### Community 14 - "json"
Cohesion: 0.13
Nodes (9): main(), tc(), tok(), write_md(), build(), beat_pictures(), build(), main() (+1 more)

### Community 16 - "Партия 3 — ошибка 3 и пауза под рекламу (18 шт.)"
Cohesion: 0.06
Nodes (30): cover — ОБЛОЖКА: огромная золотая гора из кубиков трескается и летит в камеру, тёмно-синий фон, фонарь мигает красным, P01 · 0:00.0–0:06.9 — три огромные золотые горы из кубиков (уже есть: scene-02), P02 · 0:07.2–0:12.4 — горы рассыпаются в пыль (уже есть: scene-04), P03 · 0:13.0–0:15.8 — старая книга в золотом переплёте на резной подставке — «это не выдумка», P04 · 0:15.9–0:20.6 — бескрайняя равнина ночью, много маленьких золотых гор из кубиков, некоторые начинают рассыпаться, P05 · 0:21.4–0:27.3 — библиотека, фонарь и семь светящихся карточек дугой (отсылка к серии 2), P06 · 0:27.8–0:32.4 — шесть золотых плиток в ряд в тёмной синей библиотеке, над ними фонарь, P07 · 0:32.8–0:36.0 — крупно: шестая плитка тёмно-красная и треснутая, остальные тусклые (+22 more)

### Community 17 - "caption_groups_meaning"
Cohesion: 0.43
Nodes (5): caption_groups_meaning(), chars(), is_soft(), size(), split()

### Community 19 - "os"
Cohesion: 0.09
Nodes (9): banner(), crescent(), gold_text(), preview(), bar_len(), flat_run(), main(), gold_fill() (+1 more)

## Knowledge Gaps
- **5 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Серия 3 — картинки под озвучку (промпты)` connect `Партия 3 — ошибка 3 и пауза под рекламу (18 шт.)` to `Партия 4 — ошибки 4, 5 и 6 (28 шт.)`, `Партия 2 — ошибки 1 и 2 (25 шт.)`, `Партия 5 — повторение, лекарство, дуа, призыв, заставка (17 шт.)`?**
  _High betweenness centrality (0.261) - this node is a cross-community bridge._
- **Should `Серия 2 — длинное видео в новом стиле: картинки + субтитры` be split into smaller, more focused modules?**
  _Cohesion score 0.07407407407407407 - nodes in this community are weakly interconnected._
- **Why does `Серия 2 — «7 уведомлений, которые придут в твою могилу» (длинное видео + 8 Shorts)` connect `Серия 2 — «7 уведомлений, которые придут в твою могилу» (длинное видео + 8 Shorts)` to `Серия 2 — длинное видео в новом стиле: картинки + субтитры`, `8 Shorts + 8 TikTok`?**
  _High betweenness centrality (0.124) - this node is a cross-community bridge._
- **Should `Партия 4 — ошибки 4, 5 и 6 (28 шт.)` be split into smaller, more focused modules?**
  _Cohesion score 0.06451612903225806 - nodes in this community are weakly interconnected._
- **Why does `Партия 4 — ошибки 4, 5 и 6 (28 шт.)` connect `Партия 4 — ошибки 4, 5 и 6 (28 шт.)` to `Партия 3 — ошибка 3 и пауза под рекламу (18 шт.)`?**
  _High betweenness centrality (0.097) - this node is a cross-community bridge._
- **Should `Партия 2 — ошибки 1 и 2 (25 шт.)` be split into smaller, more focused modules?**
  _Cohesion score 0.07692307692307693 - nodes in this community are weakly interconnected._
- **Should `Серия 2 — «7 уведомлений, которые придут в твою могилу» (длинное видео + 8 Shorts)` be split into smaller, more focused modules?**
  _Cohesion score 0.0625 - nodes in this community are weakly interconnected._