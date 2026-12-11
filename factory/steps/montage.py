"""Шаг 7. Монтаж FFmpeg: сегмент на сцену (видео-клип или кадр с Ken Burns) + голос,
склейка, фоновая музыка, субтитры. Результат: final/video.mp4 + final/subs.srt."""
import re

from ..providers import media_duration, run_ffmpeg
from .images import image_path
from .video import clip_path
from .voice import audio_path

FPS = 30
PAD = 0.35  # пауза после фразы, с


def _size(ctx):
    return (1920, 1080) if ctx.settings.get("aspect", "16:9") == "16:9" else (1080, 1920)


def _ts(t):
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int((s % 1) * 1000):03d}"


def _chunks(text, max_words=8):
    out = []
    for sent in re.split(r"(?<=[.!?…])\s+", text.strip()):
        words = sent.split()
        out += [" ".join(words[i:i + max_words]) for i in range(0, len(words), max_words)]
    return [c for c in out if c]


def build_srt(items):
    """items: [(start, duration, text)] -> SRT, время чанков пропорционально длине текста."""
    lines, idx = [], 1
    for start, dur, text in items:
        chunks = _chunks(text)
        total = sum(len(c) for c in chunks) or 1
        t = start
        for c in chunks:
            d = (dur - PAD) * len(c) / total
            lines += [str(idx), f"{_ts(t)} --> {_ts(t + d)}", c, ""]
            idx += 1
            t += d
    return "\n".join(lines)


def _segment(ctx, sc, dur, dest):
    w, h = _size(ctx)
    audio = audio_path(ctx, sc["n"])
    clip = clip_path(ctx, sc["n"])
    afilter = f"[1:a]aresample=48000,apad,atrim=0:{dur:.3f}[a]"
    if clip.exists():
        inputs = ["-stream_loop", "-1", "-i", str(clip)]
        vfilter = f"[0:v]scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},fps={FPS},format=yuv420p[v]"
    else:
        frames = int(dur * FPS) + 1
        # чередуем наезд и отъезд, чтобы монтаж не выглядел однообразно
        zoom = "min(zoom+0.0007,1.15)" if sc["n"] % 2 else "if(eq(on,0),1.15,max(zoom-0.0007,1.0))"
        inputs = ["-i", str(image_path(ctx, sc["n"]))]
        vfilter = (f"[0:v]scale={w * 2}:{h * 2}:force_original_aspect_ratio=increase,crop={w * 2}:{h * 2},"
                   f"zoompan=z='{zoom}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={w}x{h}:fps={FPS},"
                   f"format=yuv420p[v]")
    run_ffmpeg([*inputs, "-i", str(audio), "-filter_complex", f"{vfilter};{afilter}",
                "-map", "[v]", "-map", "[a]", "-t", f"{dur:.3f}",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-r", str(FPS),
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", str(dest)])


def run(ctx):
    scenes = ctx.script().get("scenes", [])
    segdir = ctx.dir / "segments"
    segdir.mkdir(exist_ok=True)
    t, srt_items, listing = 0.0, [], []
    for sc in scenes:
        ctx.check_cancel()
        if not audio_path(ctx, sc["n"]).exists() or not image_path(ctx, sc["n"]).exists():
            raise RuntimeError(f"Нет кадра или озвучки для сцены {sc['n']}")
        dur = media_duration(audio_path(ctx, sc["n"])) + PAD
        seg = segdir / f"seg_{sc['n']:03d}.mp4"
        sig = f"{dur:.3f}|{clip_path(ctx, sc['n']).exists()}"
        sigf = seg.with_suffix(".sig")
        newest_src = max(p.stat().st_mtime for p in (audio_path(ctx, sc["n"]), image_path(ctx, sc["n"]),
                                                     clip_path(ctx, sc["n"])) if p.exists())
        if not (seg.exists() and sigf.exists() and sigf.read_text() == sig and seg.stat().st_mtime > newest_src):
            ctx.log(f"Монтаж сегмента {sc['n']}/{len(scenes)}")
            _segment(ctx, sc, dur, seg)
            sigf.write_text(sig)
        listing.append(f"file '{seg.name}'")
        srt_items.append((t, dur, sc["narration"]))
        t += dur
    (segdir / "list.txt").write_text("\n".join(listing), encoding="utf-8")
    final = ctx.dir / "final"
    final.mkdir(exist_ok=True)
    joined = final / "_joined.mp4"
    run_ffmpeg(["-f", "concat", "-safe", "0", "-i", "list.txt", "-c", "copy", str(joined)], cwd=segdir)
    (final / "subs.srt").write_text(build_srt(srt_items), encoding="utf-8")

    args = ["-i", joined.name]
    music = next(iter(sorted(ctx.dir.glob("music.*"))), None)
    vol = float(ctx.settings.get("music_volume", 0.12))
    if music:
        args += ["-stream_loop", "-1", "-i", str(music)]
        afilter = f"[1:a]volume={vol}[m];[0:a][m]amix=inputs=2:duration=first:dropout_transition=0,volume=2[a]"
    else:
        afilter = "[0:a]anull[a]"
    if ctx.settings.get("subtitles", True):
        fs = 18 if ctx.settings.get("aspect", "16:9") == "16:9" else 14
        vfilter = (f"[0:v]subtitles=subs.srt:force_style='FontName=Arial,FontSize={fs},Bold=1,"
                   f"PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,MarginV=40'[v]")
    else:
        vfilter = "[0:v]null[v]"
    ctx.log("Финальный рендер")
    run_ffmpeg([*args, "-filter_complex", f"{vfilter};{afilter}", "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "video.mp4"], cwd=final)
    joined.unlink(missing_ok=True)
    ctx.log(f"Видео готово: {final / 'video.mp4'} ({t / 60:.1f} мин)")
