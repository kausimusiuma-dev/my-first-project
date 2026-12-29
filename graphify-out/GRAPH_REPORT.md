# Graph Report - my-first-project  (2026-12-29)

## Corpus Check
- 33 files · ~96,353 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 405 nodes · 574 edges · 20 communities (15 shown, 5 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS · INFERRED: 1 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `dfc85747`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Серия 2 — длинное видео в новом стиле: картинки + субтитры
- ep04_gfx.py
- Длинное видео — сценарий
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
- os
- render_cartoon/README.md
- Партия 3 — ошибка 3 и пауза под рекламу (18 шт.)
- caption_groups_meaning
- Сценарий лонга (FR + RU, тайминги по прикидке до озвучки)
- os

## God Nodes (most connected - your core abstractions)
1. `Партия 4 — ошибки 4, 5 и 6 (28 шт.)` - 31 edges
2. `Партия 2 — ошибки 1 и 2 (25 шт.)` - 26 edges
3. `Партия 5 — повторение, лекарство, дуа, призыв, заставка (17 шт.)` - 24 edges
4. `Партия 3 — ошибка 3 и пауза под рекламу (18 шт.)` - 19 edges
5. `Серия 2 — длинное видео в новом стиле: картинки + субтитры` - 15 edges
6. `Сценарий лонга (FR + RU, тайминги по прикидке до озвучки)` - 14 edges
7. `Длинное видео — сценарий` - 14 edges
8. `Сценарий лонга ≈ 10 минут (FR + RU, озвучено 27.12) — без людей, картинка под каждую фразу` - 14 edges
9. `action_card()` - 13 edges
10. `demo()` - 13 edges

## Surprising Connections (you probably didn't know these)
- `demo()` --calls--> `os`  [EXTRACTED]
  videos/render_cartoon/ep04_gfx.py →   _Bridges community 1 → community 14_
- `demo()` --calls--> `subprocess`  [EXTRACTED]
  videos/render_cartoon/ep04_gfx.py →   _Bridges community 1 → community 13_
- `decode()` --calls--> `subprocess`  [EXTRACTED]
  videos/render_cartoon/ep03_build.py →   _Bridges community 14 → community 13_
- `init()` --calls--> `caption_groups_meaning()`  [EXTRACTED]
  videos/render_cartoon/cartoon.py → videos/render_cartoon/cartoon.py  _Bridges community 13 → community 17_
- `main()` --calls--> `os`  [EXTRACTED]
  videos/render_cartoon/prep.py →   _Bridges community 19 → community 14_

## Import Cycles
- None detected.

## Communities (20 total, 5 thin omitted)

### Community 0 - "Серия 2 — длинное видео в новом стиле: картинки + субтитры"
Cohesion: 0.07
Nodes (24): Версия TikTok (62 с) — озвучка, Версия YouTube Shorts (27 с) — озвучка, Превью (обложка), Серия 1 — «Три уведомления» (Trois notifications), Текст на экране (обе версии), Тексты для публикации, 0:00 — Крючок, 0:25 — Хадис о семи делах (+16 more)

### Community 1 - "ep04_gfx.py"
Cohesion: 0.15
Nodes (19): action_card(), back_out(), caption(), clamp(), dawn_placeholder(), demo(), dhikr_card(), draw_scale() (+11 more)

### Community 2 - "Длинное видео — сценарий"
Cohesion: 0.14
Nodes (14): 0:00 — Крючок, 0:25 — Хадис о семи делах, 1:02 — Уведомление 1/7 — знание 📚, 1:42 — Уведомление 2/7 — праведный ребёнок 🤲, 2:27 — Уведомление 3/7 — Коран в наследство 📖, 3:15 — Короткий призыв подписаться, 3:22 — Уведомление 4/7 — мечеть 🕌, 4:08 — Уведомление 5/7 — дом для путника 🏠 (+6 more)

### Community 3 - "Партия 4 — ошибки 4, 5 и 6 (28 шт.)"
Cohesion: 0.06
Nodes (31): P52 · 4:44.6–4:48.0 — пустыня под вечер, солнечные часы с длинной тенью, мечеть на горизонте, P53 · 4:48.5–4:57.6 — золотая гора из кубиков растворяется в песок в оранжевом свете, P54 · 4:58.4–5:01.6 — огромные песочные часы: золотые кубики падают и исчезают, P55 · 5:01.8–5:09.4 — уютный дом на закате: окна гаснут одно за другим, вещи становятся прозрачными — потеря семьи и имущества, P56 · 5:10.0–5:15.1 — стол: ноутбук, тетради, пакет с покупками, часы на стене показывают около четырёх — суета, P57 · 5:15.2–5:17.7 — рядом с заваленным столом лучом солнца освещён свёрнутый молитвенный коврик — испытание, P58 · 5:18.4–5:20.4 — латунный будильник звенит на столе, фонарь рядом ярко светится, P59 · 5:20.5–5:23.5 — весы: маленький кубик против горы кубиков (+23 more)

### Community 4 - "r3d.js"
Cohesion: 0.22
Nodes (4): { chromium }, fs, path, {spawn}

### Community 5 - "Партия 2 — ошибки 1 и 2 (25 шт.)"
Cohesion: 0.05
Nodes (37): cover — ОБЛОЖКА: огромная золотая гора из кубиков трескается и летит в камеру, тёмно-синий фон, фонарь мигает красным, P01 · 0:00.0–0:06.9 — три огромные золотые горы из кубиков (уже есть: scene-02), P02 · 0:07.2–0:12.4 — горы рассыпаются в пыль (уже есть: scene-04), P03 · 0:13.0–0:15.8 — старая книга в золотом переплёте на резной подставке — «это не выдумка», P04 · 0:15.9–0:20.6 — бескрайняя равнина ночью, много маленьких золотых гор из кубиков, некоторые начинают рассыпаться, P05 · 0:21.4–0:27.3 — библиотека, фонарь и семь светящихся карточек дугой (отсылка к серии 2), P06 · 0:27.8–0:32.4 — шесть золотых плиток в ряд в тёмной синей библиотеке, над ними фонарь, P07 · 0:32.8–0:36.0 — крупно: шестая плитка тёмно-красная и треснутая, остальные тусклые (+29 more)

### Community 6 - "Серия 2 — «7 уведомлений, которые придут в твою могилу» (длинное видео + 8 Shorts)"
Cohesion: 0.07
Nodes (27): 8 Shorts + 8 TikTok, Short 1/8 — знание 📚, Short 2/8 — праведный ребёнок 🤲, Short 3/8 — Коран в наследство 📖, Short 4/8 — мечеть 🕌, Short 5/8 — дом для путника 🏠, Short 6/8 — вода 💧, Short 7/8 — милостыня при жизни 🪙 (+19 more)

### Community 7 - "Партия 5 — повторение, лекарство, дуа, призыв, заставка (17 шт.)"
Cohesion: 0.08
Nodes (24): P100 · 8:39.9–8:43.0 — гладкий чёрный камень ночью, по нему едва заметная цепочка крошечных точек, P101 · 8:43.4–8:56.4 — пустая карточка из пергамента с золотой орнаментальной рамкой (текст дуа впишет код), P102 · 8:58.1–9:03.7 — шесть плиток в ряд, фонарь опускается к низу кадра, искры летят вниз — «напиши номер», P103 · 9:04.1–9:11.2 — светящаяся книга: золотые нити света тянутся от неё к множеству домов в долине, P104 · заставка в конце — ЗАСТАВКА: рассвет над куполами и минаретами (код добавит название канала и кнопку), P82 · 7:18.6–7:21.8 — повтор P09 — ошибка 1, P83 · 7:22.1–7:24.0 — повтор P23 — ошибка 2, P84 · 7:24.2–7:26.9 — повтор P34 — ошибка 3 (+16 more)

### Community 8 - "Сценарий лонга ≈ 10 минут (FR + RU, озвучено 27.12) — мультяшный мир без людей + фонарь-проводник"
Cohesion: 0.07
Nodes (27): 0:00 — Крючок · ✅ озвучен и собран (40,6 с), 0:42 — Ошибка 1/6 — показуха (рия), 2:13 — Ошибка 2/6 — попрекать тем, что дал, 3:11 — Ошибка 3/6 — банкрот (язык и несправедливость), 4:48 — Пауза — место для рекламы в середине, 5:01 — Ошибка 4/6 — пропускать намаз аср, 5:47 — Ошибка 5/6 — решать за Аллаха, кого Он не простит, 6:41 — Ошибка 6/6 — грехи наедине (+19 more)

### Community 13 - "cartoon.py"
Cohesion: 0.13
Nodes (29): alpha_mul(), back(), background(), black_level(), bottom_gradient(), caption_groups(), clamp(), draw_caption() (+21 more)

### Community 14 - "os"
Cohesion: 0.07
Nodes (18): align_beats(), decode(), hook(), long(), make_dua_card(), norm(), sentence_end(), shots_for() (+10 more)

### Community 16 - "Партия 3 — ошибка 3 и пауза под рекламу (18 шт.)"
Cohesion: 0.11
Nodes (19): P34 · 3:00.3–3:06.4 — сундук с золотыми кубиками, кубики утекают по светящимся ручьям к чужим ящикам, P35 · 3:07.2–3:13.4 — старый двор у колодца в сумерках, над ним светится большой знак вопроса, P36 · 3:13.8–3:19.1 — вывернутый пустой кошелёк на пустом рыночном прилавке, P37 · 3:19.6–3:25.6 — большой закрытый сундук светится на рассветной равнине, P38 · 3:25.8–3:31.7 — сундук открыт: золотые кубики с иконками — коврик, полумесяц, монета, P39 · 3:32.1–3:35.5 — из темноты вылетают острые красные облачка речи с дымом, P40 · 3:35.7–3:39.8 — разбитый кувшин с рассыпанными монетами, треснувший щит, буря — несправедливость, P41 · 3:40.2–3:43.6 — кубики из сундука улетают по пяти лучам в пять пустых ящиков (+11 more)

### Community 17 - "caption_groups_meaning"
Cohesion: 0.43
Nodes (5): caption_groups_meaning(), chars(), is_soft(), size(), split()

### Community 18 - "Сценарий лонга (FR + RU, тайминги по прикидке до озвучки)"
Cohesion: 0.09
Nodes (23): 7 Shorts 9:16 (нарезка из лонга, 25–30 с), Адаб (нормы шариата), Весы Судного дня, Все источники, Вызов на 7 дней, Дело 1/7 — два лёгких слова, Дело 2/7 — хвала, которая наполняет весы, Дело 3/7 — сура «Аль-Ихлас» (+15 more)

### Community 19 - "os"
Cohesion: 0.11
Nodes (12): arc_mask(), avatar(), banner(), crescent(), gold_mask(), gold_text(), preview(), bar_len() (+4 more)

## Knowledge Gaps
- **5 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Серия 3 — картинки под озвучку (промпты)` connect `Партия 2 — ошибки 1 и 2 (25 шт.)` to `Партия 3 — ошибка 3 и пауза под рекламу (18 шт.)`, `Партия 4 — ошибки 4, 5 и 6 (28 шт.)`, `Партия 5 — повторение, лекарство, дуа, призыв, заставка (17 шт.)`?**
  _High betweenness centrality (0.223) - this node is a cross-community bridge._
- **Should `Серия 2 — длинное видео в новом стиле: картинки + субтитры` be split into smaller, more focused modules?**
  _Cohesion score 0.06896551724137931 - nodes in this community are weakly interconnected._
- **Why does `Серия 2 — «7 уведомлений, которые придут в твою могилу» (длинное видео + 8 Shorts)` connect `Серия 2 — «7 уведомлений, которые придут в твою могилу» (длинное видео + 8 Shorts)` to `Серия 2 — длинное видео в новом стиле: картинки + субтитры`, `Длинное видео — сценарий`?**
  _High betweenness centrality (0.102) - this node is a cross-community bridge._
- **Should `ep04_gfx.py` be split into smaller, more focused modules?**
  _Cohesion score 0.14583333333333334 - nodes in this community are weakly interconnected._
- **Why does `Партия 4 — ошибки 4, 5 и 6 (28 шт.)` connect `Партия 4 — ошибки 4, 5 и 6 (28 шт.)` to `Партия 2 — ошибки 1 и 2 (25 шт.)`?**
  _High betweenness centrality (0.080) - this node is a cross-community bridge._
- **Should `Длинное видео — сценарий` be split into smaller, more focused modules?**
  _Cohesion score 0.14285714285714285 - nodes in this community are weakly interconnected._
- **Should `Партия 4 — ошибки 4, 5 и 6 (28 шт.)` be split into smaller, more focused modules?**
  _Cohesion score 0.06451612903225806 - nodes in this community are weakly interconnected._