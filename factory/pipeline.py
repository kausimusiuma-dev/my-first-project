"""Оркестратор: упорядоченные шаги, каждый идемпотентен (пропускает готовые файлы),
поэтому любую задачу можно перезапустить/продолжить без повторной оплаты готового."""
import shutil
import time
import traceback

from . import db
from .context import BudgetExceeded, Cancelled, Ctx
from .steps import analyze, characters, images, montage, script, seo, thumbnail, video, voice

STEPS = {
    "analyze": ("Анализ конкурента", analyze.run),
    "script": ("Сценарий", script.run),
    "characters": ("Персонажи", characters.run),
    "images": ("Кадры", images.run),
    "video": ("Оживление кадров", video.run),
    "voice": ("Озвучка", voice.run),
    "montage": ("Монтаж", montage.run),
    "seo": ("Название/теги", seo.run),
    "thumbnail": ("Обложка", thumbnail.run),
}
ALL = list(STEPS)
UNTIL_SCRIPT = ["analyze", "script"]
AFTER_SCRIPT = ALL[2:]

# что удалить, чтобы шаг выполнился заново целиком
OUTPUTS = {"analyze": ["analysis"], "script": ["script.json", "script.md"], "characters": ["characters"],
           "images": ["images"], "video": ["clips"], "voice": ["audio"], "montage": ["segments", "final/video.mp4"],
           "seo": ["final/seo.json", "final/metadata.txt"], "thumbnail": ["final/thumbnail.jpg", "final/thumb_base.png"]}


def clear_step(ctx: Ctx, step: str):
    for rel in OUTPUTS[step]:
        p = ctx.dir / rel
        if p.is_dir():
            shutil.rmtree(p)
        else:
            p.unlink(missing_ok=True)


def run_job(job: dict):
    project = db.get_project(job["project_id"])
    ctx = Ctx(project, job_id=job["id"])
    try:
        for step in [s for s in ALL if s in job["steps"]]:
            ctx.check_cancel()
            db.set_job(job["id"], current_step=step)
            title, fn = STEPS[step]
            ctx.log(f"=== {title} ===")
            fn(ctx)
        db.set_job(job["id"], status="done", current_step=None, finished_at=time.time())
        ctx.log("Задача завершена")
    except Cancelled:
        db.set_job(job["id"], status="cancelled", finished_at=time.time())
        ctx.log("Задача отменена пользователем")
    except BudgetExceeded as e:
        db.set_job(job["id"], status="failed", error=str(e), finished_at=time.time())
        ctx.log(f"СТОП: {e}")
    except Exception as e:
        db.set_job(job["id"], status="failed", error=f"{e}", finished_at=time.time())
        ctx.log(f"ОШИБКА: {e}\n{traceback.format_exc()}")
