# Graph Report - my-first-project  (2026-12-27)

## Corpus Check
- 17 files · ~25,851 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 147 nodes · 185 edges · 16 communities (10 shown, 6 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 1 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `594d5d7d`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Серия 2 — длинное видео в новом стиле: картинки + субтитры
- Длинное видео — сценарий
- Серия 1 — «Три уведомления» (Trois notifications)
- Сценарий лонга в 3D-стиле (FR + RU)
- r3d.js
- 8 Shorts + 8 TikTok
- Готовые тексты для загрузки Shorts и TikTok (копировать как есть)
- Серия 2 — «7 уведомлений, которые придут в твою могилу» (длинное видео + 8 Shorts)
- Серия 3 — «6 ошибок, которые стирают твои благие дела»
- CLAUDE.md
- .claude/CLAUDE.md
- README.md
- render3d/README.md
- cartoon.py
- thumb.py
- render_cartoon/README.md

## God Nodes (most connected - your core abstractions)
1. `Серия 2 — длинное видео в новом стиле: картинки + субтитры` - 15 edges
2. `Длинное видео — сценарий` - 14 edges
3. `Серия 2 — «7 уведомлений, которые придут в твою могилу» (длинное видео + 8 Shorts)` - 12 edges
4. `Сценарий лонга в 3D-стиле (FR + RU)` - 11 edges
5. `init()` - 9 edges
6. `main()` - 9 edges
7. `Серия 3 — «6 ошибок, которые стирают твои благие дела»` - 9 edges
8. `8 Shorts + 8 TikTok` - 9 edges
9. `Готовые тексты для загрузки Shorts и TikTok (копировать как есть)` - 9 edges
10. `frame()` - 8 edges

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
Cohesion: 0.33
Nodes (6): Версия TikTok (62 с) — озвучка, Версия YouTube Shorts (27 с) — озвучка, Превью (обложка), Серия 1 — «Три уведомления» (Trois notifications), Текст на экране (обе версии), Тексты для публикации

### Community 3 - "Сценарий лонга в 3D-стиле (FR + RU)"
Cohesion: 0.18
Nodes (11): 0:00 — Крючок (40,6 с) · ✅ превью сделано, Дуа против скрытого ширка · 3D-карточка дуа, Лекарство (≈ 60 с) · гора снова растёт, Ошибка 1/6 — показуха (рия), Ошибка 2/6 — попрекать тем, что дал, Ошибка 3/6 — банкрот (язык и несправедливость), Ошибка 4/6 — пропускать намаз аср, Ошибка 5/6 — решать за Аллаха, кого Он не простит (+3 more)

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

### Community 8 - "Серия 3 — «6 ошибок, которые стирают твои благие дела»"
Cohesion: 0.22
Nodes (9): Все источники, Идея, Название, обложка, Новый дизайн: «3D-графика: слова + образы», Расходы, Результат теста: крючок в мультяшном стиле (27.12.2026), Серия 3 — «6 ошибок, которые стирают твои благие дела», Тест стиля «мультяшный ведущий» по референсу (25.12.2026) (+1 more)

### Community 13 - "cartoon.py"
Cohesion: 0.15
Nodes (22): alpha_mul(), back(), background(), bottom_gradient(), caption_groups(), clamp(), draw_caption(), draw_pills() (+14 more)

## Knowledge Gaps
- **6 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Серия 2 — «7 уведомлений, которые придут в твою могилу» (длинное видео + 8 Shorts)` connect `Серия 2 — «7 уведомлений, которые придут в твою могилу» (длинное видео + 8 Shorts)` to `Длинное видео — сценарий`, `8 Shorts + 8 TikTok`, `Готовые тексты для загрузки Shorts и TikTok (копировать как есть)`?**
  _High betweenness centrality (0.236) - this node is a cross-community bridge._
- **Should `Серия 2 — длинное видео в новом стиле: картинки + субтитры` be split into smaller, more focused modules?**
  _Cohesion score 0.13333333333333333 - nodes in this community are weakly interconnected._
- **Why does `Серия 3 — «6 ошибок, которые стирают твои благие дела»` connect `Серия 3 — «6 ошибок, которые стирают твои благие дела»` to `Сценарий лонга в 3D-стиле (FR + RU)`, `Серия 2 — «7 уведомлений, которые придут в твою могилу» (длинное видео + 8 Shorts)`?**
  _High betweenness centrality (0.133) - this node is a cross-community bridge._
- **Should `Длинное видео — сценарий` be split into smaller, more focused modules?**
  _Cohesion score 0.14285714285714285 - nodes in this community are weakly interconnected._
- **Why does `Серия 2 — длинное видео в новом стиле: картинки + субтитры` connect `Серия 2 — длинное видео в новом стиле: картинки + субтитры` to `Серия 2 — «7 уведомлений, которые придут в твою могилу» (длинное видео + 8 Shorts)`?**
  _High betweenness centrality (0.105) - this node is a cross-community bridge._
- **Should `Серия 2 — «7 уведомлений, которые придут в твою могилу» (длинное видео + 8 Shorts)` be split into smaller, more focused modules?**
  _Cohesion score 0.14285714285714285 - nodes in this community are weakly interconnected._