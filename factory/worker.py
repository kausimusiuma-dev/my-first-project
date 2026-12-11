"""Воркер очереди. Запуск:  python -m factory.worker
Один процесс на сервере обслуживает всех пользователей; WORKERS задач параллельно."""
import threading
import time

from . import db
from .config import MOCK, WORKERS
from .pipeline import run_job


def loop(n: int, stop: threading.Event):
    while not stop.is_set():
        job = db.claim_job()
        if not job:
            time.sleep(2)
            continue
        print(f"[worker {n}] job #{job['id']} ({job['owner']}): {job['steps']}", flush=True)
        run_job(job)


def main(once: bool = False):
    db.requeue_interrupted()  # задачи, прерванные выключением ПК, продолжатся с места остановки
    print(f"Worker started: {WORKERS} потоков{' (MOCK)' if MOCK else ''}", flush=True)
    stop = threading.Event()
    threads = [threading.Thread(target=loop, args=(i, stop), daemon=True) for i in range(WORKERS)]
    for t in threads:
        t.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        stop.set()


if __name__ == "__main__":
    main()
