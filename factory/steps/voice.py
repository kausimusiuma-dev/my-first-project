"""Шаг 6. Озвучка по сценам (Edge-TTS бесплатно или ElevenLabs)."""
from ..providers import tts


def audio_path(ctx, n):
    return ctx.dir / "audio" / f"scene_{n:03d}.mp3"


def run(ctx):
    scenes = ctx.script().get("scenes", [])
    for sc in scenes:
        ctx.check_cancel()
        p = audio_path(ctx, sc["n"])
        if p.exists():
            continue
        ctx.log(f"Озвучка {sc['n']}/{len(scenes)}")
        tts(ctx, sc["narration"], ctx.path("audio", p.name))
