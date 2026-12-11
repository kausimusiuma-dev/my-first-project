"""Шаг 2. Сценарий: персонажи + сцены (текст диктора, визуальный промпт, тип кадра)."""
from ..context import write_json
from ..providers import llm_json

WPM = {"ru": 130, "en": 150}


def _mock(n, topic):
    return {"title": f"Демо: {topic}",
            "characters": [{"id": "hero", "name": "Герой", "description": "young explorer, red jacket"}],
            "scenes": [{"n": i + 1, "narration": f"Это демо-сцена номер {i + 1} про {topic}.",
                        "visual": f"scene {i + 1}, explorer in a forest", "characters": ["hero"] if i % 2 == 0 else [],
                        "motion": "video" if i < 2 else "image", "camera": "slow push in"}
                       for i in range(n)]}


def to_markdown(s: dict) -> str:
    lines = [f"# {s.get('title', '')}", ""]
    for c in s.get("characters", []):
        lines.append(f"- **{c['name']}** (`{c['id']}`): {c['description']}")
    lines.append("")
    for sc in s.get("scenes", []):
        lines += [f"## Сцена {sc['n']} [{sc.get('motion', 'image')}]", sc["narration"], "",
                  f"_Кадр:_ {sc['visual']}", ""]
    return "\n".join(lines)


def run(ctx):
    out = ctx.path("script.json")
    if out.exists():
        ctx.log("Сценарий уже есть — пропуск")
        return
    st = ctx.settings
    style = ctx.style()
    lang = st.get("language", "ru")
    minutes = float(st.get("duration_min", 8))
    n_scenes = max(3, round(minutes * 60 / float(st.get("scene_seconds", 8))))
    words = int(minutes * WPM.get(lang, 140))
    topic = st.get("topic") or (style.get("topic_ideas") or ["тема на выбор"])[0]
    ctx.log(f"Пишу сценарий: «{topic}», ~{words} слов, {n_scenes} сцен")
    script = llm_json(
        ctx,
        "Ты сценарист YouTube. Пишешь оригинальные сценарии, удерживающие внимание.",
        f"""Тема: {topic}
Язык диктора: {lang}. Длина: ~{words} слов всего, ровно {n_scenes} сцен.
Стиль канала (ориентир): {style}
Постоянные персонажи пользователя (используй, если подходят): {st.get('characters_text', '')}
Пожелания: {st.get('notes', '')}

Верни JSON:
{{"title": "...",
 "characters": [{{"id": "латиница_без_пробелов", "name": "...", "description": "подробная внешность на английском: возраст, лицо, причёска, одежда, цвета"}}],
 "scenes": [{{"n": 1, "narration": "текст диктора", "visual": "промпт кадра на английском, без описания внешности героев (только их действие и окружение)",
   "characters": ["id"...], "motion": "video или image", "camera": "движение камеры на английском"}}]}}
Первая сцена — сильный хук. "video" ставь только для самых динамичных сцен (не больше {st.get('max_video_scenes', 4)}).""",
        mock=lambda: _mock(n_scenes, topic))
    for i, sc in enumerate(script.get("scenes", []), 1):
        sc["n"] = i
    write_json(out, script)
    ctx.path("script.md").write_text(to_markdown(script), encoding="utf-8")
    ctx.log(f"Сценарий готов: {len(script.get('scenes', []))} сцен")
