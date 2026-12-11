"""Шаг 3. Референсы постоянных персонажей (один раз на проект, можно загрузить свои)."""
from ..providers import generate_image


def ref_path(ctx, char_id):
    return ctx.dir / "characters" / f"{char_id}.png"


def run(ctx):
    style = ctx.style().get("visual_style", "")
    for c in ctx.script().get("characters", []):
        ctx.check_cancel()
        p = ref_path(ctx, c["id"])
        if p.exists():
            continue
        ctx.log(f"Референс персонажа: {c['name']}")
        generate_image(ctx, f"{style}. Character reference, full body, front view, plain neutral "
                            f"background, consistent design: {c['description']}", ctx.path("characters", p.name),
                       aspect=ctx.settings.get("aspect", "16:9"))
