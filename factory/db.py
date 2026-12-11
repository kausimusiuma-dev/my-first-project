"""SQLite: проекты, очередь задач, учёт расходов. Один файл, без отдельного сервера БД."""
import json
import sqlite3
import time

from .config import DATA_DIR, DB_PATH

SCHEMA = """
CREATE TABLE IF NOT EXISTS projects(
  id INTEGER PRIMARY KEY AUTOINCREMENT, owner TEXT NOT NULL, name TEXT NOT NULL,
  source_url TEXT, settings TEXT NOT NULL, created_at REAL NOT NULL);
CREATE TABLE IF NOT EXISTS jobs(
  id INTEGER PRIMARY KEY AUTOINCREMENT, project_id INTEGER NOT NULL, owner TEXT NOT NULL,
  steps TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'queued', current_step TEXT, error TEXT,
  created_at REAL, started_at REAL, finished_at REAL);
CREATE TABLE IF NOT EXISTS costs(
  id INTEGER PRIMARY KEY AUTOINCREMENT, owner TEXT, project_id INTEGER, provider TEXT,
  model TEXT, usd REAL, created_at REAL);
CREATE INDEX IF NOT EXISTS jobs_status ON jobs(status);
"""


def connect() -> sqlite3.Connection:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    c = sqlite3.connect(DB_PATH, timeout=30, isolation_level=None, check_same_thread=False)
    c.row_factory = sqlite3.Row
    c.execute("PRAGMA journal_mode=WAL")
    c.executescript(SCHEMA)
    return c


def _d(row):
    if row is None:
        return None
    d = dict(row)
    for k in ("settings", "steps"):
        if k in d and isinstance(d[k], str):
            d[k] = json.loads(d[k])
    return d


# ---------- проекты ----------
def create_project(owner, name, source_url, settings) -> int:
    c = connect()
    cur = c.execute("INSERT INTO projects(owner,name,source_url,settings,created_at) VALUES(?,?,?,?,?)",
                    (owner, name, source_url, json.dumps(settings, ensure_ascii=False), time.time()))
    return cur.lastrowid


def get_project(pid):
    return _d(connect().execute("SELECT * FROM projects WHERE id=?", (pid,)).fetchone())


def update_settings(pid, settings):
    connect().execute("UPDATE projects SET settings=? WHERE id=?",
                      (json.dumps(settings, ensure_ascii=False), pid))


def list_projects(owner):
    rows = connect().execute("SELECT * FROM projects WHERE owner=? ORDER BY id DESC", (owner,))
    return [_d(r) for r in rows]


# ---------- очередь ----------
def enqueue(project_id, owner, steps) -> int:
    c = connect()
    cur = c.execute("INSERT INTO jobs(project_id,owner,steps,created_at) VALUES(?,?,?,?)",
                    (project_id, owner, json.dumps(steps), time.time()))
    return cur.lastrowid


def claim_job():
    """Атомарно берёт следующую задачу. Справедливость: сначала тот, у кого меньше
    запущенных задач; один проект никогда не обрабатывается двумя воркерами сразу."""
    c = connect()
    c.execute("BEGIN IMMEDIATE")
    try:
        row = c.execute("""
          SELECT j.* FROM jobs j WHERE j.status='queued'
            AND j.project_id NOT IN (SELECT project_id FROM jobs WHERE status='running')
          ORDER BY (SELECT COUNT(*) FROM jobs r WHERE r.owner=j.owner AND r.status='running'), j.id
          LIMIT 1""").fetchone()
        if row:
            c.execute("UPDATE jobs SET status='running', started_at=? WHERE id=?",
                      (time.time(), row["id"]))
        c.execute("COMMIT")
    except Exception:
        c.execute("ROLLBACK")
        raise
    return _d(row)


def set_job(job_id, **fields):
    if not fields:
        return
    cols = ", ".join(f"{k}=?" for k in fields)
    connect().execute(f"UPDATE jobs SET {cols} WHERE id=?", (*fields.values(), job_id))


def job_status(job_id):
    r = connect().execute("SELECT status FROM jobs WHERE id=?", (job_id,)).fetchone()
    return r["status"] if r else None


def jobs_for_project(pid):
    return [_d(r) for r in connect().execute(
        "SELECT * FROM jobs WHERE project_id=? ORDER BY id DESC", (pid,))]


def all_active_jobs():
    return [_d(r) for r in connect().execute(
        "SELECT j.id, j.owner, j.status, j.current_step, j.created_at, p.name FROM jobs j "
        "JOIN projects p ON p.id=j.project_id WHERE j.status IN ('queued','running','cancel_requested') "
        "ORDER BY j.id")]


def requeue_interrupted():
    connect().execute("UPDATE jobs SET status='queued' WHERE status IN ('running','cancel_requested')")


# ---------- расходы ----------
def add_cost(owner, project_id, provider, model, usd):
    connect().execute("INSERT INTO costs(owner,project_id,provider,model,usd,created_at) VALUES(?,?,?,?,?,?)",
                      (owner, project_id, provider, model, float(usd), time.time()))


def month_spent(owner) -> float:
    t = time.localtime()
    start = time.mktime((t.tm_year, t.tm_mon, 1, 0, 0, 0, 0, 0, -1))
    r = connect().execute("SELECT COALESCE(SUM(usd),0) s FROM costs WHERE owner=? AND created_at>=?",
                          (owner, start)).fetchone()
    return float(r["s"])


def costs_summary(owner):
    return [dict(r) for r in connect().execute(
        "SELECT p.name project, c.provider, c.model, ROUND(SUM(c.usd),3) usd, COUNT(*) calls "
        "FROM costs c LEFT JOIN projects p ON p.id=c.project_id WHERE c.owner=? "
        "GROUP BY c.project_id, c.provider, c.model ORDER BY c.project_id DESC", (owner,))]
