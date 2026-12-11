"""Контекст выполнения шага: папка проекта, настройки, ключи владельца, лог, отмена, бюджет."""
import json
import time
from dataclasses import dataclass, field
from pathlib import Path

from . import db
from .config import PROJECTS_DIR, user_budget, user_keys


class Cancelled(Exception):
    pass


class BudgetExceeded(Exception):
    pass


def project_dir(owner: str, pid: int) -> Path:
    d = PROJECTS_DIR / owner / f"{pid:05d}"
    d.mkdir(parents=True, exist_ok=True)
    return d


def read_json(path: Path, default=None):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return default


def write_json(path: Path, data):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    tmp = Path(str(path) + ".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(path)


@dataclass
class Ctx:
    project: dict
    job_id: int | None = None
    keys: dict = field(default_factory=dict)

    def __post_init__(self):
        self.owner = self.project["owner"]
        self.pid = self.project["id"]
        self.settings = self.project["settings"]
        self.dir = project_dir(self.owner, self.pid)
        self.keys = self.keys or user_keys(self.owner)

    def path(self, *parts) -> Path:
        p = self.dir.joinpath(*parts)
        p.parent.mkdir(parents=True, exist_ok=True)
        return p

    def log(self, msg: str):
        line = f"[{time.strftime('%H:%M:%S')}] {msg}"
        print(f"[{self.owner}/{self.pid}] {line}", flush=True)
        with open(self.dir / "log.txt", "a", encoding="utf-8") as f:
            f.write(line + "\n")

    def check_cancel(self):
        if self.job_id and db.job_status(self.job_id) == "cancel_requested":
            raise Cancelled()

    def ensure_budget(self, estimate_usd: float):
        limit = user_budget(self.owner)
        if limit and db.month_spent(self.owner) + estimate_usd > limit:
            raise BudgetExceeded(f"Месячный бюджет {limit}$ исчерпан для {self.owner}")

    def cost(self, provider, model, usd):
        db.add_cost(self.owner, self.pid, provider, model, usd)

    # удобные геттеры
    def style(self) -> dict:
        return read_json(self.dir / "analysis" / "style.json", {}) or {}

    def script(self) -> dict:
        return read_json(self.dir / "script.json", {}) or {}
