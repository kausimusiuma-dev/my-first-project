"""Глобальные настройки, модели, цены (оценочные) и пользователи."""
import os
from pathlib import Path

import yaml
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")

DATA_DIR = Path(os.getenv("DATA_DIR", str(ROOT / "data"))).resolve()
PROJECTS_DIR = DATA_DIR / "projects"
DB_PATH = DATA_DIR / "factory.db"
USERS_FILE = ROOT / "users.yaml"

MOCK = os.getenv("MOCK", "0") == "1"
WORKERS = int(os.getenv("WORKERS", "2"))
FFMPEG = os.getenv("FFMPEG", "ffmpeg")
FFPROBE = os.getenv("FFPROBE", "ffprobe")

LLM_MODEL = os.getenv("LLM_MODEL", "anthropic/claude-sonnet-4.5")
IMAGE_MODEL = os.getenv("IMAGE_MODEL", "fal-ai/nano-banana")
IMAGE_EDIT_MODEL = os.getenv("IMAGE_EDIT_MODEL", "fal-ai/nano-banana/edit")

# Видео-модели fal.ai: id + сборщик аргументов + оценка цены за один клип (USD).
# Имена параметров у моделей отличаются — при смене версии модели правьте здесь.
VIDEO_MODELS = {
    "veo3-fast": {
        "id": "fal-ai/veo3/fast/image-to-video",
        "args": lambda prompt, url: {"prompt": prompt, "image_url": url, "duration": "8s",
                                     "generate_audio": False, "resolution": "720p"},
        "usd": 0.80,
    },
    "seedance-pro": {
        "id": "fal-ai/bytedance/seedance/v1/pro/image-to-video",
        "args": lambda prompt, url: {"prompt": prompt, "image_url": url, "duration": "5",
                                     "resolution": "1080p"},
        "usd": 0.62,
    },
    "kling-2.1": {
        "id": "fal-ai/kling-video/v2.1/standard/image-to-video",
        "args": lambda prompt, url: {"prompt": prompt, "image_url": url, "duration": "5"},
        "usd": 0.25,
    },
}

PRICES = {  # грубые оценки для учёта бюджета; реальные списания смотрите в кабинетах
    "image": 0.04,
    "elevenlabs_per_1k_chars": 0.30,
    "llm_fallback_per_call": 0.05,
}

EDGE_VOICES = {
    "ru": ["ru-RU-DmitryNeural", "ru-RU-SvetlanaNeural"],
    "en": ["en-US-AndrewNeural", "en-US-AvaNeural", "en-US-GuyNeural", "en-GB-RyanNeural"],
    "uk": ["uk-UA-OstapNeural", "uk-UA-PolinaNeural"],
    "kk": ["kk-KZ-DauletNeural", "kk-KZ-AigulNeural"],
    "de": ["de-DE-ConradNeural"], "es": ["es-ES-AlvaroNeural"],
}

KEY_NAMES = ["OPENROUTER_API_KEY", "FAL_KEY", "ELEVENLABS_API_KEY"]


def load_users() -> dict:
    if not USERS_FILE.exists():
        return {}
    return (yaml.safe_load(USERS_FILE.read_text(encoding="utf-8")) or {}).get("users", {}) or {}


def save_users(users: dict) -> None:
    USERS_FILE.write_text(yaml.safe_dump({"users": users}, allow_unicode=True, sort_keys=False),
                          encoding="utf-8")


def user_keys(username: str) -> dict:
    """Ключи пользователя: свои из users.yaml, иначе общие из .env."""
    own = (load_users().get(username, {}) or {}).get("keys", {}) or {}
    return {k: (own.get(k) or os.getenv(k, "")) for k in KEY_NAMES}


def user_budget(username: str) -> float:
    return float((load_users().get(username, {}) or {}).get("monthly_budget_usd", 0) or 0)
