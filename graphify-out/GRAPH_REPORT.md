# Graph Report - my-first-project  (2026-12-27)

## Corpus Check
- 21 files · ~38,326 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 196 nodes · 234 edges · 16 communities (10 shown, 6 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS · INFERRED: 1 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `ac2c7bac`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Серия 2 — длинное видео в новом стиле: картинки + субтитры
- Длинное видео — сценарий
- Серия 1 — «Три уведомления» (Trois notifications)
- Серия 3 — промпты для роутера: мультяшный мир без людей + фонарь-проводник
- r3d.js
- 8 Shorts + 8 TikTok
- Готовые тексты для загрузки Shorts и TikTok (копировать как есть)
- Серия 2 — «7 уведомлений, которые придут в твою могилу» (длинное видео + 8 Shorts)
- Сценарий лонга ≈ 10 минут (FR + RU) — мультяшный мир без людей + фонарь-проводник
- CLAUDE.md
- .claude/CLAUDE.md
- README.md
- render3d/README.md
- cartoon.py
- thumb.py
- render_cartoon/README.md

## God Nodes (most connected - your core abstractions)
1. `Серия 3 — промпты для роутера: мультяшный мир без людей + фонарь-проводник` - 44 edges
2. `Серия 2 — длинное видео в новом стиле: картинки + субтитры` - 15 edges
3. `Сценарий лонга ≈ 10 минут (FR + RU) — мультяшный мир без людей + фонарь-проводник` - 14 edges
4. `Длинное видео — сценарий` - 14 edges
5. `Серия 2 — «7 уведомлений, которые придут в твою могилу» (длинное видео + 8 Shorts)` - 12 edges
6. `Серия 3 — «6 ошибок, которые стирают твои благие дела»` - 9 edges
7. `init()` - 9 edges
8. `main()` - 9 edges
9. `8 Shorts + 8 TikTok` - 9 edges
10. `Готовые тексты для загрузки Shorts и TikTok (копировать как есть)` - 9 edges

## Surprising Connections (you probably didn't know these)
- None detected - all connections are within the same source files.

## Import Cycles
- None detected.

## Communities (16 total, 6 thin omitted)

### Community 0 - "Серия 2 — длинное видео в новом стиле: картинки + субтитры"
Cohesion: 0.13
Nodes (15): 0:00 — Крючок, 0:25 — Хадис о семи делах, 1:02 — Уведомление 1/7 — знание 📚, 1:42 — Уведомление 2/7 — праведный ребёнок 🤲, 2:27 — Уведомление 3/7 — Коран в наследство 📖, 3:15 — Короткий призыв подписаться, 3:22 — Уведомление 4/7 — мечеть 🕌, 4:08 — Уведомление 5/7 — дом для путника 🏠 (+7 more)

### Community 1 - "Длинное видео — сценарий"
Cohesion: 0.14
Nodes (14): 0:00 — Крючок, 0:25 — Хадис о семи делах, 1:02 — Уведомление 1/7 — знание 📚, 1:42 — Уведомление 2/7 — праведный ребёнок 🤲, 2:27 — Уведомление 3/7 — Коран в наследство 📖, 3:15 — Короткий призыв подписаться, 3:22 — Уведомление 4/7 — мечеть 🕌, 4:08 — Уведомление 5/7 — дом для путника 🏠 (+6 more)

### Community 2 - "Серия 1 — «Три уведомления» (Trois notifications)"
Cohesion: 0.29
Nodes (6): Версия TikTok (62 с) — озвучка, Версия YouTube Shorts (27 с) — озвучка, Превью (обложка), Серия 1 — «Три уведомления» (Trois notifications), Текст на экране (обе версии), Тексты для публикации

### Community 3 - "Серия 3 — промпты для роутера: мультяшный мир без людей + фонарь-проводник"
Cohesion: 0.05
Nodes (44): cover — ОБЛОЖКА: огромная золотая гора из кубиков трескается и рассыпается прямо в камеру, тёмно-синий фон, маленький фонарь мигает красным, scene-01 — пустая уютная библиотека, в центре парит золотой фонарь, scene-03 — фонарь рядом с маленькой парящей золотой горой из кубиков; вокруг иконки: коврик, полумесяц, монеты, scene-05 — старая светящаяся книга на резной подставке, над ней тускло светит фонарь (серьёзный тон), scene-06 — библиотека, фонарь слева, дугой появляются 7 золотых карточек с иконками (отсылка к серии 2), scene-07 — ночная синяя библиотека, фонарь тревожно мигает красным; 6 плиток в ряд: 5 золотых загораются, 6-я вспыхивает красным с трещиной, scene-08 — высокая резная дверь приоткрыта, из неё льётся свет, фонарь летит к двери по дорожке света, scene-09 — ошибка 1: золотой кубик на пьедестале под прожектором, вокруг объективы камер и телефонов; фонарь тревожно мерцает (+36 more)

### Community 4 - "r3d.js"
Cohesion: 0.22
Nodes (4): { chromium }, fs, path, {spawn}

### Community 5 - "8 Shorts + 8 TikTok"
Cohesion: 0.22
Nodes (9): 8 Shorts + 8 TikTok, Short 1/8 — знание 📚, Short 2/8 — праведный ребёнок 🤲, Short 3/8 — Коран в наследство 📖, Short 4/8 — мечеть 🕌, Short 5/8 — дом для путника 🏠, Short 6/8 — вода 💧, Short 7/8 — милостыня при жизни 🪙 (+1 more)

### Community 6 - "Готовые тексты для загрузки Shorts и TikTok (копировать как есть)"
Cohesion: 0.22
Nodes (9): Готовые тексты для загрузки Shorts и TikTok (копировать как есть), Часть 1/8 — Награда в могиле? 📲, Часть 2/8 — «Откуда у меня эта степень?» 🤲, Часть 3/8 — Эта книга будет говорить за тебя после смерти 📖, Часть 4/8 — Мечеть… размером с птичье гнездо 🕌, Часть 5/8 — Путник наших дней 🏠, Часть 6/8 — Колодец за умершую мать 💧, Часть 7/8 — Не жди, пока душа подступит к горлу ⏳ (+1 more)

### Community 7 - "Серия 2 — «7 уведомлений, которые придут в твою могилу» (длинное видео + 8 Shorts)"
Cohesion: 0.14
Nodes (10): Готовые файлы, Источники (сверить перед публикацией), Картинки на каждый пункт (16.12.2026), Название, описание, превью длинного видео, План (по дням), Расходы, Серия 2 — «7 уведомлений, которые придут в твою могилу» (длинное видео + 8 Shorts), Состав пакета (+2 more)

### Community 8 - "Сценарий лонга ≈ 10 минут (FR + RU) — мультяшный мир без людей + фонарь-проводник"
Cohesion: 0.09
Nodes (22): 0:00 — Крючок · ✅ озвучен и собран (40,6 с), 0:40 — Ошибка 1/6 — показуха (рия), 10:18 — Призыв и концовка, 10:36 — Заставка (15 с), 2:24 — Ошибка 2/6 — попрекать тем, что дал, 3:28 — Ошибка 3/6 — банкрот (язык и несправедливость), 5:13 — Пауза — место для рекламы в середине, 5:28 — Ошибка 4/6 — пропускать намаз аср (+14 more)

### Community 13 - "cartoon.py"
Cohesion: 0.15
Nodes (22): alpha_mul(), back(), background(), bottom_gradient(), caption_groups(), clamp(), draw_caption(), draw_pills() (+14 more)

## Knowledge Gaps
- **6 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Серия 3 — промпты для роутера: мультяшный мир без людей + фонарь-проводник` connect `Серия 3 — промпты для роутера: мультяшный мир без людей + фонарь-проводник` to `Серия 2 — «7 уведомлений, которые придут в твою могилу» (длинное видео + 8 Shorts)`?**
  _High betweenness centrality (0.255) - this node is a cross-community bridge._
- **Should `Серия 2 — длинное видео в новом стиле: картинки + субтитры` be split into smaller, more focused modules?**
  _Cohesion score 0.13333333333333333 - nodes in this community are weakly interconnected._
- **Why does `Серия 2 — «7 уведомлений, которые придут в твою могилу» (длинное видео + 8 Shorts)` connect `Серия 2 — «7 уведомлений, которые придут в твою могилу» (длинное видео + 8 Shorts)` to `Длинное видео — сценарий`, `8 Shorts + 8 TikTok`, `Готовые тексты для загрузки Shorts и TikTok (копировать как есть)`?**
  _High betweenness centrality (0.231) - this node is a cross-community bridge._
- **Should `Длинное видео — сценарий` be split into smaller, more focused modules?**
  _Cohesion score 0.14285714285714285 - nodes in this community are weakly interconnected._
- **Why does `Серия 3 — «6 ошибок, которые стирают твои благие дела»` connect `Сценарий лонга ≈ 10 минут (FR + RU) — мультяшный мир без людей + фонарь-проводник` to `Серия 2 — «7 уведомлений, которые придут в твою могилу» (длинное видео + 8 Shorts)`?**
  _High betweenness centrality (0.132) - this node is a cross-community bridge._
- **Should `Серия 3 — промпты для роутера: мультяшный мир без людей + фонарь-проводник` be split into smaller, more focused modules?**
  _Cohesion score 0.045454545454545456 - nodes in this community are weakly interconnected._
- **Should `Серия 2 — «7 уведомлений, которые придут в твою могилу» (длинное видео + 8 Shorts)` be split into smaller, more focused modules?**
  _Cohesion score 0.14285714285714285 - nodes in this community are weakly interconnected._