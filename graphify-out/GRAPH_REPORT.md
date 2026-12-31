# Graph Report - my-first-project  (2026-12-31)

## Corpus Check
- 56 files · ~173,286 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 665 nodes · 1216 edges · 28 communities (21 shown, 7 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 13 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `97f45995`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Серия 2 — длинное видео в новом стиле: картинки + субтитры
- ep04_gfx.py
- ep04_render.py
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
- ep04_shorts.py
- Партия 3 — ошибка 3 и пауза под рекламу (18 шт.)
- Сценарий лонга (FR + RU, тайминги — оценка до озвучки)
- Сценарий лонга (FR + RU, тайминги по прикидке до озвучки)
- ep03_build.py
- numpy
- thumb.py
- json
- ep03_plan.py
- ep04_build.py
- ep05_render.py
- json
- Сценарий лонга (FR + RU)

## God Nodes (most connected - your core abstractions)
1. `Партия 4 — ошибки 4, 5 и 6 (28 шт.)` - 31 edges
2. `Партия 2 — ошибки 1 и 2 (25 шт.)` - 26 edges
3. `Партия 5 — повторение, лекарство, дуа, призыв, заставка (17 шт.)` - 24 edges
4. `font()` - 21 edges
5. `Партия 3 — ошибка 3 и пауза под рекламу (18 шт.)` - 19 edges
6. `Серия 2 — длинное видео в новом стиле: картинки + субтитры` - 15 edges
7. `Сценарий лонга (FR + RU, точные тайминги готового ролика 11:03)` - 14 edges
8. `Сценарий лонга (FR + RU, точные тайминги готового ролика 11:46)` - 14 edges
9. `Длинное видео — сценарий` - 14 edges
10. `Сценарий лонга ≈ 10 минут (FR + RU, озвучено 27.12) — без людей, картинка под каждую фразу` - 14 edges

## Surprising Connections (you probably didn't know these)
- `render_cartoon — сборка роликов в стиле «мультяшный ведущий»` --references--> `plate_layer()`  [INFERRED]
  videos/render_cartoon/README.md → videos/render_cartoon/ep04_gfx.py
- `draw_stamps()` --calls--> `back_out()`  [EXTRACTED]
  videos/render_cartoon/ep04_render.py → videos/render_cartoon/ep04_gfx.py
- `frame()` --calls--> `back_out()`  [EXTRACTED]
  videos/render_cartoon/ep04_shorts.py → videos/render_cartoon/ep04_gfx.py
- `draw_caption()` --calls--> `caption_layer()`  [EXTRACTED]
  videos/render_cartoon/ep04_render.py → videos/render_cartoon/ep04_gfx.py
- `frame()` --calls--> `caption_layer()`  [EXTRACTED]
  videos/render_cartoon/ep04_shorts.py → videos/render_cartoon/ep04_gfx.py

## Import Cycles
- None detected.

## Communities (28 total, 7 thin omitted)

### Community 0 - "Серия 2 — длинное видео в новом стиле: картинки + субтитры"
Cohesion: 0.07
Nodes (25): Версия TikTok (62 с) — озвучка, Версия YouTube Shorts (27 с) — озвучка, Превью (обложка), Серия 1 — «Три уведомления» (Trois notifications), Текст на экране (обе версии), Тексты для публикации, 0:00 — Крючок, 0:25 — Хадис о семи делах (+17 more)

### Community 1 - "ep04_gfx.py"
Cohesion: 0.06
Nodes (50): action_card(), back_out(), caption(), caption_layer(), clamp(), _crop_layer(), dawn_placeholder(), demo() (+42 more)

### Community 2 - "ep04_render.py"
Cohesion: 0.14
Nodes (23): caption_groups_meaning(), chars(), is_soft(), size(), split(), motes_fast(), active(), after_card() (+15 more)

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
Cohesion: 0.05
Nodes (41): 0:00 — Крючок, 0:25 — Хадис о семи делах, 1:02 — Уведомление 1/7 — знание 📚, 1:42 — Уведомление 2/7 — праведный ребёнок 🤲, 2:27 — Уведомление 3/7 — Коран в наследство 📖, 3:15 — Короткий призыв подписаться, 3:22 — Уведомление 4/7 — мечеть 🕌, 4:08 — Уведомление 5/7 — дом для путника 🏠 (+33 more)

### Community 7 - "Партия 5 — повторение, лекарство, дуа, призыв, заставка (17 шт.)"
Cohesion: 0.06
Nodes (35): cover — ОБЛОЖКА: огромная золотая гора из кубиков трескается и летит в камеру, тёмно-синий фон, фонарь мигает красным, P01 · 0:00.0–0:06.9 — три огромные золотые горы из кубиков (уже есть: scene-02), P02 · 0:07.2–0:12.4 — горы рассыпаются в пыль (уже есть: scene-04), P03 · 0:13.0–0:15.8 — старая книга в золотом переплёте на резной подставке — «это не выдумка», P04 · 0:15.9–0:20.6 — бескрайняя равнина ночью, много маленьких золотых гор из кубиков, некоторые начинают рассыпаться, P05 · 0:21.4–0:27.3 — библиотека, фонарь и семь светящихся карточек дугой (отсылка к серии 2), P06 · 0:27.8–0:32.4 — шесть золотых плиток в ряд в тёмной синей библиотеке, над ними фонарь, P07 · 0:32.8–0:36.0 — крупно: шестая плитка тёмно-красная и треснутая, остальные тусклые (+27 more)

### Community 8 - "Сценарий лонга ≈ 10 минут (FR + RU, озвучено 27.12) — мультяшный мир без людей + фонарь-проводник"
Cohesion: 0.07
Nodes (27): 0:00 — Крючок · ✅ озвучен и собран (40,6 с), 0:42 — Ошибка 1/6 — показуха (рия), 2:13 — Ошибка 2/6 — попрекать тем, что дал, 3:11 — Ошибка 3/6 — банкрот (язык и несправедливость), 4:48 — Пауза — место для рекламы в середине, 5:01 — Ошибка 4/6 — пропускать намаз аср, 5:47 — Ошибка 5/6 — решать за Аллаха, кого Он не простит, 6:41 — Ошибка 6/6 — грехи наедине (+19 more)

### Community 13 - "cartoon.py"
Cohesion: 0.12
Nodes (31): alpha_mul(), back(), background(), black_level(), bottom_gradient(), caption_groups(), clamp(), draw_caption() (+23 more)

### Community 15 - "ep04_shorts.py"
Cohesion: 0.10
Nodes (31): pill_layer(), alpha(), build(), cut_pts(), m(), remap(), endplate_layer(), fade() (+23 more)

### Community 16 - "Партия 3 — ошибка 3 и пауза под рекламу (18 шт.)"
Cohesion: 0.11
Nodes (19): P34 · 3:00.3–3:06.4 — сундук с золотыми кубиками, кубики утекают по светящимся ручьям к чужим ящикам, P35 · 3:07.2–3:13.4 — старый двор у колодца в сумерках, над ним светится большой знак вопроса, P36 · 3:13.8–3:19.1 — вывернутый пустой кошелёк на пустом рыночном прилавке, P37 · 3:19.6–3:25.6 — большой закрытый сундук светится на рассветной равнине, P38 · 3:25.8–3:31.7 — сундук открыт: золотые кубики с иконками — коврик, полумесяц, монета, P39 · 3:32.1–3:35.5 — из темноты вылетают острые красные облачка речи с дымом, P40 · 3:35.7–3:39.8 — разбитый кувшин с рассыпанными монетами, треснувший щит, буря — несправедливость, P41 · 3:40.2–3:43.6 — кубики из сундука улетают по пяти лучам в пять пустых ящиков (+11 more)

### Community 17 - "Сценарий лонга (FR + RU, тайминги — оценка до озвучки)"
Cohesion: 0.07
Nodes (30): 5 Shorts 9:16 — по ≈ 25 с, каждый начинается с крючка и ведёт на лонг, Short 1 (24,9 с, исправлен 30.12) · `laisse-une-trace_ep5_short1.mp4`, Short 2 (30,7 с, исправлен 30.12) · `laisse-une-trace_ep5_short2.mp4`, Short 3 (29,9 с, исправлен 30.12) · `laisse-une-trace_ep5_short3.mp4`, Short 4 (31,8 с, исправлен 30.12) · `laisse-une-trace_ep5_short4.mp4`, Short 5 (32,8 с, исправлен 30.12) · `laisse-une-trace_ep5_short5.mp4`, Адаб (нормы шариата), Все источники (+22 more)

### Community 18 - "Сценарий лонга (FR + RU, тайминги по прикидке до озвучки)"
Cohesion: 0.05
Nodes (35): 7 Shorts 9:16 — по 25 с, каждый начинается с крючка и ведёт на лонг, Short 1 (26,1 с) · `laisse-une-trace_ep4_short1.mp4`, Short 2 (25,2 с) · `laisse-une-trace_ep4_short2.mp4`, Short 3 (24,6 с) · `laisse-une-trace_ep4_short3.mp4`, Short 4 (31,0 с, исправлен 30.12) · `laisse-une-trace_ep4_short4.mp4`, Short 5 (30,0 с, исправлен 30.12) · `laisse-une-trace_ep4_short5.mp4`, Short 6 (30,9 с, исправлен 30.12) · `laisse-une-trace_ep4_short6.mp4`, Short 7 (32,8 с, исправлен 30.12) · `laisse-une-trace_ep4_short7.mp4` (+27 more)

### Community 19 - "ep03_build.py"
Cohesion: 0.21
Nodes (9): align_beats(), decode(), hook(), long(), make_dua_card(), norm(), sentence_end(), shots_for() (+1 more)

### Community 20 - "numpy"
Cohesion: 0.13
Nodes (24): arc_mask(), avatar(), banner(), crescent(), gold_mask(), gold_text(), preview(), bar_len() (+16 more)

### Community 22 - "json"
Cohesion: 0.36
Nodes (4): beat_pictures(), build(), main(), tc()

### Community 23 - "ep03_plan.py"
Cohesion: 0.36
Nodes (4): main(), tc(), tok(), write_md()

### Community 24 - "ep04_build.py"
Cohesion: 0.19
Nodes (7): align_beats(), find_anchor(), main(), norm(), tts(), align_beats(), main()

### Community 25 - "ep05_render.py"
Cohesion: 0.19
Nodes (21): active(), after_card(), background(), blend_rise(), bottom_grad(), cache_get(), clamp(), draw_arabic() (+13 more)

### Community 27 - "Сценарий лонга (FR + RU)"
Cohesion: 0.11
Nodes (18): Адаб (нормы шариата), Все источники, Вступление: без осуждения, что будет в ролике, Идея, Крючок (с первой секунды, петля закрывается в части 5), Название, обложка, Shorts (план), Пауза 2 — второе место для рекламы, Пауза — место для рекламы в середине (+10 more)

## Knowledge Gaps
- **7 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Серия 3 — картинки под озвучку (промпты)` connect `Партия 5 — повторение, лекарство, дуа, призыв, заставка (17 шт.)` to `Партия 3 — ошибка 3 и пауза под рекламу (18 шт.)`, `Партия 4 — ошибки 4, 5 и 6 (28 шт.)`, `Партия 2 — ошибки 1 и 2 (25 шт.)`?**
  _High betweenness centrality (0.115) - this node is a cross-community bridge._
- **Should `Серия 2 — длинное видео в новом стиле: картинки + субтитры` be split into smaller, more focused modules?**
  _Cohesion score 0.06653225806451613 - nodes in this community are weakly interconnected._
- **Why does `Серия 2 — «7 уведомлений, которые придут в твою могилу» (длинное видео + 8 Shorts)` connect `Серия 2 — «7 уведомлений, которые придут в твою могилу» (длинное видео + 8 Shorts)` to `Серия 2 — длинное видео в новом стиле: картинки + субтитры`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
- **Should `ep04_gfx.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06022282445046673 - nodes in this community are weakly interconnected._
- **Should `ep04_render.py` be split into smaller, more focused modules?**
  _Cohesion score 0.14408602150537633 - nodes in this community are weakly interconnected._
- **Should `Партия 4 — ошибки 4, 5 и 6 (28 шт.)` be split into smaller, more focused modules?**
  _Cohesion score 0.06451612903225806 - nodes in this community are weakly interconnected._
- **Should `Партия 2 — ошибки 1 и 2 (25 шт.)` be split into smaller, more focused modules?**
  _Cohesion score 0.07692307692307693 - nodes in this community are weakly interconnected._