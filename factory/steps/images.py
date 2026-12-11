"""Шаг 4. Кадр на каждую сцену. Если в сцене есть персонажи — генерация с их референсами."""
from ..providers import generate_image
from .characters import ref_path


def image_path(ctx, n):
    return ctx.dir / "images" / f"scene_{n:03d}.png"


def run(ctx):
    script = ctx.script()
    style = ctx.style().get("visual_style", "")
    chars = {c["id"]: c for c in script.get("characters", [])}
    scenes = script.get("scenes", [])
    for sc in scenes:
        ctx.check_cancel()
        p = image_path(ctx, sc["n"])
        if p.exists():
            continue
        ids = [i for i in sc.get("characters", []) if i in chars]
        refs = [ref_path(ctx, i) for i in ids if ref_path(ctx, i).exists()]
        who = "; ".join(f"{chars[i]['name']}: {chars[i]['description']}" for i in ids)
        prompt = f"{style}. {sc['visual']}." + (f" Characters (keep identical to references): {who}." if who else "")
        ctx.log(f"Кадр {sc['n']}/{len(scenes)}")
        generate_image(ctx, prompt, ctx.path("images", p.name), refs=refs or None,
                       aspect=ctx.settings.get("aspect", "16:9"))
