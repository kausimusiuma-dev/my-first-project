"""Шаг 5. Оживление ключевых кадров (image-to-video: Veo / Seedance / Kling)."""
from ..providers import generate_video
from .images import image_path


def clip_path(ctx, n):
    return ctx.dir / "clips" / f"scene_{n:03d}.mp4"


def run(ctx):
    model = ctx.settings.get("video_model", "none")
    if model == "none":
        ctx.log("Видео-модель не выбрана — только статичные кадры с движением камеры")
        return
    limit = int(ctx.settings.get("max_video_scenes", 4))
    todo = [s for s in ctx.script().get("scenes", []) if s.get("motion") == "video"][:limit]
    for sc in todo:
        ctx.check_cancel()
        if clip_path(ctx, sc["n"]).exists() or not image_path(ctx, sc["n"]).exists():
            continue
        ctx.log(f"Видео для сцены {sc['n']} ({model})")
        generate_video(ctx, model, f"{sc['visual']}. Camera: {sc.get('camera', 'slow push in')}",
                       image_path(ctx, sc["n"]), ctx.path("clips", clip_path(ctx, sc["n"]).name))
