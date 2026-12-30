## graphify

This project has a knowledge graph at graphify-out/ with god nodes, community structure, and cross-file relationships.

Rules:
- When graphify-out/graph.json exists, use the graph before your first grep, search or source-file read for a codebase question, and put this rule in every subagent prompt that explores code. For a precise structural lookup, run a terse `file:line` command — `graphify def NAME`, `graphify callers NAME` / `graphify callees NAME` (add `--depth 3` for callers of callers), `graphify chain FROM TO`, `graphify importers FILE`, `graphify tests NAME`, or `graphify outline FILE`; `callers` already cross-checks with rg, so do not grep again to confirm. Use `graphify query "<question>"` for a broad question about how a feature spans files. Read raw files only for the lines these commands point to. Use `graphify path "<A>" "<B>"` for relationships and `graphify explain "<concept>"` for focused concepts. When the answer is under a Markdown heading, `graphify section "<heading>"` prints that section's text, so the .md need not be opened. These return a scoped subgraph, usually much smaller than GRAPH_REPORT.md or raw grep output.
- If graphify-out/wiki/index.md exists, use it for broad navigation instead of raw source browsing.
- Read graphify-out/GRAPH_REPORT.md only for broad architecture review or when query/path/explain do not surface enough context.
- After modifying code, run `graphify update .` to keep the graph current (AST-only, no API cost).
- A committed graphify-out/graph.json is rewritten whole on every build, so a large diff to it in a pull request is expected. Do not flag it as churn or suggest skipping the graph rebuild or its hooks.

## Видео для канала «Laisse une trace»

- Отвечай пользователю по-русски.
- Каждый сделанный ролик сразу записывай в `videos/`: строка в каталоге `videos/README.md` и отдельный файл серии `videos/epNN-<slug>.md`. В файле — французский текст и русский перевод всего: озвучка по таймингам, текст на экране, название, описание, хэштеги, закреплённый комментарий, источник (хадис/аят с номером).
- Пользователю нужен русский перевод каждого ролика, чтобы знать, о чём он. Когда спрашивают о ролике или делают следующую серию, сначала прочитай `videos/`.
- Каждый ролик и каждый шортс начинается сразу с удерживающего крючка (решение пользователя 29.12.2026): первая фраза с первой секунды — сильное утверждение, число или вопрос и открытая петля, которая закрывается в конце. Никаких вступлений, приветствий и отсылок к прошлому видео в начале. Первый кадр — сразу картинка с крупной плашкой, без затемнения.
- Shorts — 25 секунд: крючок (отдельная озвученная фраза) → суть из лонга → в конце переход на лонг (озвученная фраза «полное видео — по ссылке ниже» + плашка) и ссылка на лонг в описании и в поле «Похожее видео».
- Нарезая Shorts из лонга, следить за смыслом (решение пользователя 30.12.2026, после комментария «Ça veut rien dire» под Short 4 серии 4). Каждый Short должен быть понятен человеку, который не видел лонг: голосом названо, о ком речь (имя пророка/сподвижника), кто кому что сказал; есть фраза-связка перед цитатой («Et il lui a appris une phrase», «Alors Nouh a fait une invocation»); перед «Son sens / Leur sens» прозвучало, чей это смысл и что он «écrit à l'écran»; аят и хадис не обрываются на середине; нет «il», «ils», «lui», «ça», ссылающихся на вырезанное; выводы («…et personne ne le sait») не оторваны от того, о чём они. Перед сборкой прочитать склеенный текст Short целиком как зритель без контекста. Ради смысла Short может быть длиннее 25 с (до ≈ 33 с).
