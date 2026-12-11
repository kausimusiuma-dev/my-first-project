"""Шаг 1. Анализ конкурента: метаданные канала/видео + субтитры -> style.json (через LLM)."""
import re
from pathlib import Path

from ..context import read_json, write_json
from ..providers import llm_json

TRANSCRIPT_LIMIT = 12000


def _is_channel(url: str) -> bool:
    return bool(re.search(r"youtube\.com/(@|channel/|c/|user/)", url)) and "/watch" not in url


def list_videos(url: str, top_n: int) -> list[dict]:
    from yt_dlp import YoutubeDL
    if _is_channel(url) and not re.search(r"/(videos|shorts|streams)/?$", url):
        url = url.rstrip("/") + "/videos"
    with YoutubeDL({"quiet": True, "extract_flat": "in_playlist", "skip_download": True,
                    "playlistend": 60}) as y:
        info = y.extract_info(url, download=False)
    entries = [e for e in (info.get("entries") or []) if e and e.get("id")]
    if not entries:
        return [{"id": info["id"], "title": info.get("title")}]
    entries.sort(key=lambda e: e.get("view_count") or 0, reverse=True)
    return entries[:top_n]


def _parse_vtt(text: str) -> str:
    out, prev = [], None
    for line in text.splitlines():
        if not line.strip() or "-->" in line or line.startswith(("WEBVTT", "Kind:", "Language:")):
            continue
        line = re.sub(r"<[^>]+>", "", line).strip()
        if line and line != prev:
            out.append(line)
            prev = line
    return " ".join(out)


def video_details(video_id: str, lang: str, workdir: Path) -> dict:
    from yt_dlp import YoutubeDL
    workdir.mkdir(parents=True, exist_ok=True)
    opts = {"quiet": True, "skip_download": True, "writesubtitles": True,
            "writeautomaticsub": True, "subtitleslangs": [lang, "en"], "subtitlesformat": "vtt",
            "outtmpl": str(workdir / "%(id)s.%(ext)s"), "ignoreerrors": True}
    with YoutubeDL(opts) as y:
        info = y.extract_info(f"https://www.youtube.com/watch?v={video_id}", download=True) or {}
    transcript = ""
    for f in sorted(workdir.glob(f"{video_id}*.vtt")):
        transcript = _parse_vtt(f.read_text(encoding="utf-8", errors="ignore"))
        if transcript:
            break
    return {"id": video_id, "title": info.get("title"), "description": (info.get("description") or "")[:1500],
            "tags": info.get("tags") or [], "duration": info.get("duration"),
            "view_count": info.get("view_count"), "channel": info.get("channel"),
            "thumbnail": info.get("thumbnail"), "transcript": transcript[:TRANSCRIPT_LIMIT]}


def _mock_style():
    return {"niche": "демо-ниша", "audience": "широкая", "tone": "интригующий, дружелюбный",
            "structure": ["хук", "контекст", "3 акта", "развязка", "призыв подписаться"],
            "hook_patterns": ["вопрос", "шокирующий факт"], "pacing": "смена кадра каждые 5-8 с",
            "avg_duration_min": 8, "visual_style": "cinematic digital painting, warm light, 16:9",
            "narration_style": "от третьего лица, короткие фразы",
            "title_patterns": ["Как ... за ...", "Почему ..."], "thumbnail_style": "крупное лицо + 3 слова",
            "recurring_characters": [], "topic_ideas": ["Демо-тема 1", "Демо-тема 2"]}


def run(ctx):
    out = ctx.path("analysis", "style.json")
    if out.exists():
        ctx.log("Анализ уже есть — пропуск")
        return
    url = (ctx.project.get("source_url") or "").strip()
    lang = ctx.settings.get("language", "ru")
    videos = []
    if url:
        ctx.log(f"Получаю список видео: {url}")
        try:
            for e in list_videos(url, int(ctx.settings.get("analyze_top_n", 3))):
                ctx.check_cancel()
                ctx.log(f"  разбираю: {e.get('title') or e['id']}")
                videos.append(video_details(e["id"], lang, ctx.dir / "analysis" / "raw"))
        except Exception as ex:  # YouTube мог не отдать — продолжаем с тем, что есть
            ctx.log(f"  yt-dlp: {ex}")
    write_json(ctx.path("analysis", "videos.json"), videos)

    brief = "\n\n".join(
        f"### {v['title']} ({v.get('view_count')} просмотров, {v.get('duration')} с)\n"
        f"Теги: {', '.join(v['tags'][:20])}\nОписание: {v['description'][:500]}\n"
        f"Транскрипт: {v['transcript'][:6000]}" for v in videos) or "Источник не задан."
    style = llm_json(
        ctx,
        "Ты аналитик YouTube. Разбираешь стиль канала, чтобы сделать СВОЙ оригинальный ролик "
        "в похожем формате. Не копируй тексты и не пересказывай чужие видео.",
        f"""Пользовательская заметка: {ctx.settings.get('notes', '')}
Материалы конкурента:
{brief}

Верни JSON с ключами: niche, audience, tone, structure (список блоков), hook_patterns,
pacing, avg_duration_min, visual_style (английский промпт-стиль для генерации картинок),
narration_style, title_patterns, thumbnail_style, recurring_characters (список {{name, description}}),
topic_ideas (10 новых оригинальных тем в этом формате).""",
        mock=_mock_style)
    write_json(out, style)
    ctx.log("Анализ стиля готов")
