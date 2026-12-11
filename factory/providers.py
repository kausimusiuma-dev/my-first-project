"""Обёртки над платными API (OpenRouter, fal.ai, ElevenLabs) + бесплатный Edge-TTS + ffmpeg.
В режиме MOCK=1 вместо API используются локальные заглушки — для проверки всей цепочки."""
import asyncio
import json
import re
import subprocess
import textwrap
from pathlib import Path

import requests
from PIL import Image, ImageDraw, ImageFont

from .config import (FFMPEG, FFPROBE, IMAGE_EDIT_MODEL, IMAGE_MODEL, LLM_MODEL, MOCK, PRICES,
                     VIDEO_MODELS)

# ====================================================================== LLM (OpenRouter)

def _parse_json(text: str):
    text = text.strip()
    m = re.search(r"```(?:json)?\s*(.*?)```", text, re.S)
    if m:
        text = m.group(1)
    start = min([i for i in (text.find("{"), text.find("[")) if i >= 0], default=0)
    return json.loads(text[start:])


def llm_json(ctx, system: str, user: str, mock=None, model: str | None = None,
             max_tokens: int = 16000) -> dict:
    """Запрос к LLM с ответом строго в JSON. mock — callable, возвращающий заглушку."""
    if MOCK:
        return mock() if mock else {}
    key = ctx.keys.get("OPENROUTER_API_KEY")
    if not key:
        raise RuntimeError("Нет OPENROUTER_API_KEY (в .env или users.yaml)")
    model = model or ctx.settings.get("llm_model") or LLM_MODEL
    ctx.ensure_budget(PRICES["llm_fallback_per_call"])
    last_err = None
    for attempt in range(3):
        r = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
            json={"model": model, "max_tokens": max_tokens,
                  "messages": [{"role": "system", "content": system + "\nОтвечай ТОЛЬКО валидным JSON."},
                               {"role": "user", "content": user}],
                  "response_format": {"type": "json_object"},
                  "usage": {"include": True}},
            timeout=600)
        if r.status_code >= 400:
            last_err = f"OpenRouter {r.status_code}: {r.text[:500]}"
            continue
        data = r.json()
        usage = data.get("usage") or {}
        ctx.cost("openrouter", model, usage.get("cost") or PRICES["llm_fallback_per_call"])
        try:
            return _parse_json(data["choices"][0]["message"]["content"])
        except (ValueError, KeyError, IndexError) as e:
            last_err = f"Невалидный JSON от модели: {e}"
            ctx.log(f"LLM: {last_err}, повтор {attempt + 1}")
    raise RuntimeError(last_err)


# ====================================================================== fal.ai

def _fal(ctx):
    import fal_client
    key = ctx.keys.get("FAL_KEY")
    if not key:
        raise RuntimeError("Нет FAL_KEY (в .env или users.yaml)")
    return fal_client.SyncClient(key=key, default_timeout=900)


def download(url: str, dest: Path) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    with requests.get(url, stream=True, timeout=600) as r:
        r.raise_for_status()
        tmp = dest.with_suffix(dest.suffix + ".part")
        with open(tmp, "wb") as f:
            for chunk in r.iter_content(1 << 20):
                f.write(chunk)
        tmp.replace(dest)
    return dest


def fal_upload(ctx, path: Path) -> str:
    """Загружает локальный файл в хранилище fal (кешируем URL рядом с файлом)."""
    cache = Path(str(path) + ".url")
    if cache.exists() and cache.stat().st_mtime >= path.stat().st_mtime:
        return cache.read_text().strip()
    url = _fal(ctx).upload_file(str(path))
    cache.write_text(url)
    return url


def generate_image(ctx, prompt: str, dest: Path, refs: list[Path] | None = None,
                   aspect: str = "16:9") -> Path:
    """Nano Banana: text-to-image, либо edit c референсами персонажей (консистентность)."""
    if MOCK:
        return mock_image(prompt, dest, aspect)
    ctx.ensure_budget(PRICES["image"])
    client = _fal(ctx)
    if refs:
        model = ctx.settings.get("image_edit_model") or IMAGE_EDIT_MODEL
        args = {"prompt": prompt, "image_urls": [fal_upload(ctx, p) for p in refs],
                "num_images": 1, "output_format": "png", "aspect_ratio": aspect}
    else:
        model = ctx.settings.get("image_model") or IMAGE_MODEL
        args = {"prompt": prompt, "num_images": 1, "output_format": "png", "aspect_ratio": aspect}
    res = client.subscribe(model, arguments=args)
    ctx.cost("fal", model, PRICES["image"])
    download(res["images"][0]["url"], dest)
    return dest


def generate_video(ctx, model_key: str, prompt: str, image: Path, dest: Path) -> Path | None:
    """Image-to-video (Veo / Seedance / Kling через fal). None в MOCK-режиме."""
    if MOCK:
        return None
    m = VIDEO_MODELS[model_key]
    ctx.ensure_budget(m["usd"])
    res = _fal(ctx).subscribe(m["id"], arguments=m["args"](prompt, fal_upload(ctx, image)))
    ctx.cost("fal", m["id"], m["usd"])
    download(res["video"]["url"], dest)
    return dest


# ====================================================================== TTS

def tts(ctx, text: str, dest: Path) -> Path:
    s = ctx.settings
    if MOCK:
        dur = max(2.0, len(text) / 15)
        run_ffmpeg(["-f", "lavfi", "-i", f"sine=frequency=220:duration={dur:.2f}",
                    "-af", "volume=0.2", str(dest)])
        return dest
    if s.get("tts_provider") == "elevenlabs":
        key = ctx.keys.get("ELEVENLABS_API_KEY")
        if not key:
            raise RuntimeError("Нет ELEVENLABS_API_KEY")
        usd = len(text) / 1000 * PRICES["elevenlabs_per_1k_chars"]
        ctx.ensure_budget(usd)
        r = requests.post(
            f"https://api.elevenlabs.io/v1/text-to-speech/{s['elevenlabs_voice_id']}"
            "?output_format=mp3_44100_128",
            headers={"xi-api-key": key},
            json={"text": text, "model_id": s.get("elevenlabs_model", "eleven_multilingual_v2")},
            timeout=300)
        r.raise_for_status()
        dest.write_bytes(r.content)
        ctx.cost("elevenlabs", "tts", usd)
        return dest
    import edge_tts  # бесплатно

    async def _go():
        await edge_tts.Communicate(text, s.get("voice", "ru-RU-DmitryNeural"),
                                   rate=s.get("voice_rate", "+0%")).save(str(dest))
    asyncio.run(_go())
    return dest


# ====================================================================== ffmpeg

def run_ffmpeg(args: list[str], cwd: Path | None = None):
    cmd = [FFMPEG, "-y", "-hide_banner", "-loglevel", "error", *args]
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"ffmpeg error: {p.stderr[-2000:]}\nCMD: {' '.join(cmd)}")


def media_duration(path: Path) -> float:
    out = subprocess.run([FFPROBE, "-v", "error", "-show_entries", "format=duration",
                          "-of", "default=nw=1:nk=1", str(path)], capture_output=True, text=True)
    return float(out.stdout.strip() or 0)


# ====================================================================== заглушки

def _font(size: int):
    for name in ("arialbd.ttf", "arial.ttf", "DejaVuSans-Bold.ttf", "DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default(size=size)


def mock_image(prompt: str, dest: Path, aspect: str = "16:9") -> Path:
    w, h = (1920, 1080) if aspect == "16:9" else (1080, 1920)
    hue = abs(hash(prompt)) % 255
    img = Image.new("RGB", (w, h), (hue, 80, 255 - hue))
    d = ImageDraw.Draw(img)
    d.multiline_text((60, 60), "\n".join(textwrap.wrap(prompt, 40)[:12]), font=_font(48),
                     fill="white")
    dest.parent.mkdir(parents=True, exist_ok=True)
    img.save(dest)
    return dest
