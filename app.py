"""Веб-интерфейс:  streamlit run app.py --server.address 0.0.0.0 --server.port 8501
Каждый пользователь видит только свои проекты, ключи и расходы."""
import io
import json
import time
import zipfile

import streamlit as st

from factory import db
from factory.config import EDGE_VOICES, MOCK, VIDEO_MODELS, user_budget
from factory.context import Ctx, project_dir, read_json, write_json
from factory.pipeline import AFTER_SCRIPT, ALL, STEPS, UNTIL_SCRIPT, clear_step
from factory.steps.script import to_markdown
from factory.users import check_password

st.set_page_config(page_title="YT Factory", page_icon="🎬", layout="wide")

STATUS = {"queued": "⏳ в очереди", "running": "⚙️ выполняется", "done": "✅ готово",
          "failed": "❌ ошибка", "cancelled": "⛔ отменено", "cancel_requested": "⛔ отменяется…"}

# ------------------------------------------------------------------ вход
if "user" not in st.session_state:
    st.title("🎬 YT Factory — вход")
    with st.form("login"):
        u = st.text_input("Логин")
        p = st.text_input("Пароль", type="password")
        if st.form_submit_button("Войти"):
            if check_password(u, p):
                st.session_state.user = u
                st.rerun()
            st.error("Неверный логин или пароль")
    st.stop()

user = st.session_state.user
with st.sidebar:
    st.markdown(f"**{user}**" + (" · `MOCK`" if MOCK else ""))
    spent, budget = db.month_spent(user), user_budget(user)
    st.progress(min(spent / budget, 1.0) if budget else 0.0,
                text=f"Расход за месяц: ${spent:.2f}" + (f" из ${budget:.0f}" if budget else ""))
    page = st.radio("Раздел", ["➕ Новый проект", "📁 Мои проекты", "⏳ Очередь", "💰 Расходы"])
    if st.button("Выйти"):
        del st.session_state["user"]
        st.rerun()


def settings_form(defaults: dict) -> dict:
    s = dict(defaults)
    c1, c2, c3 = st.columns(3)
    with c1:
        s["language"] = st.selectbox("Язык ролика", list(EDGE_VOICES), index=list(EDGE_VOICES).index(s.get("language", "ru")))
        s["duration_min"] = st.number_input("Длительность, мин", 0.5, 60.0, float(s.get("duration_min", 8)), 0.5)
        s["scene_seconds"] = st.number_input("Секунд на сцену", 3, 30, int(s.get("scene_seconds", 8)))
        s["aspect"] = st.radio("Формат", ["16:9", "9:16"], index=0 if s.get("aspect", "16:9") == "16:9" else 1, horizontal=True)
    with c2:
        vm = ["none", *VIDEO_MODELS]
        s["video_model"] = st.selectbox("Видео-модель для динамичных сцен", vm, index=vm.index(s.get("video_model", "none")))
        s["max_video_scenes"] = st.number_input("Макс. видео-сцен", 0, 50, int(s.get("max_video_scenes", 4)))
        s["subtitles"] = st.checkbox("Вшить субтитры", s.get("subtitles", True))
        s["music_volume"] = st.slider("Громкость музыки", 0.0, 0.5, float(s.get("music_volume", 0.12)))
    with c3:
        s["tts_provider"] = st.radio("Озвучка", ["edge", "elevenlabs"], index=0 if s.get("tts_provider", "edge") == "edge" else 1, horizontal=True)
        if s["tts_provider"] == "edge":
            voices = EDGE_VOICES[s["language"]]
            s["voice"] = st.selectbox("Голос", voices, index=voices.index(s["voice"]) if s.get("voice") in voices else 0)
            s["voice_rate"] = st.text_input("Скорость (например +10%)", s.get("voice_rate", "+0%"))
        else:
            s["elevenlabs_voice_id"] = st.text_input("ElevenLabs voice_id", s.get("elevenlabs_voice_id", ""))
        s["analyze_top_n"] = st.number_input("Сколько топ-видео конкурента разбирать", 1, 10, int(s.get("analyze_top_n", 3)))
    s["topic"] = st.text_input("Тема ролика (пусто — возьмём лучшую идею из анализа)", s.get("topic", ""))
    s["characters_text"] = st.text_area("Постоянные персонажи (имя: внешность), по одному в строке", s.get("characters_text", ""))
    s["notes"] = st.text_area("Пожелания к стилю/сценарию", s.get("notes", ""))
    return s


# ------------------------------------------------------------------ новый проект
if page == "➕ Новый проект":
    st.header("Новый проект")
    with st.form("new"):
        name = st.text_input("Название проекта", f"Проект {time.strftime('%d.%m %H:%M')}")
        url = st.text_input("Ссылка на канал или видео конкурента (необязательно)")
        settings = settings_form({})
        music = st.file_uploader("Фоновая музыка (mp3, необязательно)", type=["mp3", "wav", "m4a"])
        pause = st.checkbox("Остановиться после сценария, чтобы я его проверил", True)
        if st.form_submit_button("🚀 Создать и запустить"):
            pid = db.create_project(user, name, url, settings)
            if music:
                (project_dir(user, pid) / f"music.{music.name.rsplit('.', 1)[-1]}").write_bytes(music.getvalue())
            db.enqueue(pid, user, UNTIL_SCRIPT if pause else ALL)
            st.session_state.open_pid = pid
            st.success(f"Проект #{pid} поставлен в очередь. Откройте «Мои проекты».")

# ------------------------------------------------------------------ мои проекты
elif page == "📁 Мои проекты":
    projects = db.list_projects(user)
    if not projects:
        st.info("Проектов пока нет")
        st.stop()
    ids = [p["id"] for p in projects]
    default = ids.index(st.session_state.get("open_pid", ids[0])) if st.session_state.get("open_pid") in ids else 0
    pid = st.selectbox("Проект", ids, index=default, format_func=lambda i: f"#{i} {next(p['name'] for p in projects if p['id'] == i)}")
    st.session_state.open_pid = pid
    project = db.get_project(pid)
    ctx = Ctx(project)
    jobs = db.jobs_for_project(pid)
    last = jobs[0] if jobs else None

    top = st.columns([3, 1, 1])
    with top[0]:
        if last:
            step = STEPS.get(last["current_step"], ("",))[0]
            st.markdown(f"**Статус:** {STATUS.get(last['status'], last['status'])} {('— ' + step) if step else ''}")
            if last["error"]:
                st.error(last["error"][:1000])
    with top[1]:
        if st.button("🔄 Обновить"):
            st.rerun()
    with top[2]:
        if last and last["status"] in ("queued", "running") and st.button("⛔ Отменить"):
            db.set_job(last["id"], status="cancel_requested" if last["status"] == "running" else "cancelled")
            st.rerun()
    busy = bool(last and last["status"] in ("queued", "running", "cancel_requested"))

    tabs = st.tabs(["📜 Лог", "🔎 Анализ", "✍️ Сценарий", "🧑 Персонажи", "🖼 Кадры", "🎞 Результат", "⚙️ Перезапуск"])
    with tabs[0]:
        log = ctx.dir / "log.txt"
        st.code("\n".join(log.read_text(encoding="utf-8").splitlines()[-60:]) if log.exists() else "пусто")
    with tabs[1]:
        st.json(ctx.style() or {})
    with tabs[2]:
        sc = ctx.script()
        if sc:
            edited = st.text_area("script.json (можно править тексты, промпты, персонажей)",
                                  json.dumps(sc, ensure_ascii=False, indent=2), height=500)
            c1, c2 = st.columns(2)
            if c1.button("💾 Сохранить сценарий"):
                try:
                    data = json.loads(edited)
                    write_json(ctx.dir / "script.json", data)
                    (ctx.dir / "script.md").write_text(to_markdown(data), encoding="utf-8")
                    st.success("Сохранено. Для изменённых сцен удалите кадры/озвучку во вкладке «Кадры».")
                except json.JSONDecodeError as e:
                    st.error(f"Ошибка JSON: {e}")
            if c2.button("▶️ Продолжить генерацию", disabled=busy):
                db.enqueue(pid, user, AFTER_SCRIPT)
                st.rerun()
        else:
            st.info("Сценарий ещё не готов")
    with tabs[3]:
        for c in ctx.script().get("characters", []):
            p = ctx.dir / "characters" / f"{c['id']}.png"
            cols = st.columns([1, 2])
            if p.exists():
                cols[0].image(str(p))
            cols[1].markdown(f"**{c['name']}** — {c['description']}")
            up = cols[1].file_uploader(f"Свой референс для {c['name']}", type=["png", "jpg", "jpeg"], key=f"ref_{c['id']}")
            if up and cols[1].button("Заменить", key=f"rep_{c['id']}"):
                from PIL import Image
                Image.open(up).convert("RGB").save(ctx.path("characters", f"{c['id']}.png"))
                st.rerun()
    with tabs[4]:
        scenes = ctx.script().get("scenes", [])
        cols = st.columns(4)
        for i, s in enumerate(scenes):
            col = cols[i % 4]
            img = ctx.dir / "images" / f"scene_{s['n']:03d}.png"
            clip = ctx.dir / "clips" / f"scene_{s['n']:03d}.mp4"
            if clip.exists():
                col.video(str(clip))
            elif img.exists():
                col.image(str(img))
            col.caption(f"{s['n']}. {s['narration'][:120]}")
            if col.button("♻️ Перегенерировать", key=f"re_{s['n']}", disabled=busy):
                for p in (img, clip, ctx.dir / "audio" / f"scene_{s['n']:03d}.mp3"):
                    p.unlink(missing_ok=True)
                db.enqueue(pid, user, ["images", "video", "voice", "montage"])
                st.rerun()
    with tabs[5]:
        fin = ctx.dir / "final"
        if (fin / "video.mp4").exists():
            st.video(str(fin / "video.mp4"))
        if (fin / "thumbnail.jpg").exists():
            st.image(str(fin / "thumbnail.jpg"), width=480)
        if (fin / "metadata.txt").exists():
            st.text_area("Метаданные", (fin / "metadata.txt").read_text(encoding="utf-8"), height=300)
        if fin.exists() and any(fin.iterdir()):
            buf = io.BytesIO()
            with zipfile.ZipFile(buf, "w", zipfile.ZIP_STORED) as z:
                for f in fin.iterdir():
                    if f.is_file() and not f.name.startswith("_"):
                        z.write(f, f.name)
                for f in ("script.md", "script.json"):
                    if (ctx.dir / f).exists():
                        z.write(ctx.dir / f, f)
            st.download_button("⬇️ Скачать всё (zip)", buf.getvalue(), f"project_{pid}.zip")
    with tabs[6]:
        new_settings = settings_form(project["settings"])
        steps = st.multiselect("Шаги", ALL, format_func=lambda s: STEPS[s][0])
        hard = st.checkbox("Сгенерировать выбранные шаги с нуля (удалить их результаты)")
        if st.button("Запустить", disabled=busy or not steps):
            db.update_settings(pid, new_settings)
            if hard:
                for s in steps:
                    clear_step(Ctx(db.get_project(pid)), s)
            db.enqueue(pid, user, steps)
            st.rerun()

# ------------------------------------------------------------------ очередь
elif page == "⏳ Очередь":
    st.header("Общая очередь сервера")
    rows = db.all_active_jobs()
    if not rows:
        st.info("Очередь пуста")
    for r in rows:
        mine = r["owner"] == user
        st.write(f"#{r['id']} · {r['owner']} · {r['name'] if mine else '—'} · {STATUS.get(r['status'])} "
                 f"{STEPS.get(r['current_step'], ('',))[0]}")
    if st.button("🔄 Обновить"):
        st.rerun()

# ------------------------------------------------------------------ расходы
elif page == "💰 Расходы":
    st.header("Мои расходы (оценка)")
    st.caption("Цены картинок/видео — оценочные (config.PRICES/VIDEO_MODELS). LLM — фактические из OpenRouter.")
    st.dataframe(db.costs_summary(user), width="stretch")
