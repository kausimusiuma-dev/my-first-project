"""Шаг 8. Название, описание, теги, хэштеги + идея обложки -> final/metadata.txt."""
from ..context import write_json
from ..providers import llm_json


def run(ctx):
    out = ctx.path("final", "seo.json")
    if out.exists():
        ctx.log("SEO уже есть — пропуск")
        return
    script, style = ctx.script(), ctx.style()
    narration = " ".join(s["narration"] for s in script.get("scenes", []))[:6000]
    seo = llm_json(
        ctx, "Ты YouTube SEO-специалист. Пишешь кликабельные, но честные метаданные.",
        f"""Язык: {ctx.settings.get('language', 'ru')}
Рабочее название: {script.get('title')}
Паттерны названий в нише: {style.get('title_patterns')}
Стиль обложек в нише: {style.get('thumbnail_style')}
Текст ролика: {narration}

Верни JSON: titles (5 вариантов до 70 символов), description (до 1500 символов, с таймкодами-заглушками не надо),
tags (список, суммарно до 450 символов), hashtags (3-5), thumbnail_text (2-4 слова, КАПСОМ),
thumbnail_prompt (английский промпт картинки обложки без текста, яркий, крупный план).""",
        mock=lambda: {"titles": [script.get("title", "Демо")], "description": "Демо-описание",
                      "tags": ["демо", "тест"], "hashtags": ["#демо"], "thumbnail_text": "ДЕМО ОБЛОЖКА",
                      "thumbnail_prompt": "dramatic close-up of explorer, bright colors"})
    write_json(out, seo)
    txt = ["НАЗВАНИЯ:", *[f"  {i + 1}. {t}" for i, t in enumerate(seo.get("titles", []))], "",
           "ОПИСАНИЕ:", seo.get("description", ""), "", " ".join(seo.get("hashtags", [])), "",
           "ТЕГИ:", ", ".join(seo.get("tags", []))]
    ctx.path("final", "metadata.txt").write_text("\n".join(txt), encoding="utf-8")
    ctx.log("SEO готово")
