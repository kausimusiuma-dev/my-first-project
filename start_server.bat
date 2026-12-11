@echo off
REM Запуск на общем ПК: воркер очереди + веб-интерфейс, доступный по сети.
cd /d %~dp0
call .venv\Scripts\activate.bat
start "YT Factory worker" cmd /k python -m factory.worker
streamlit run app.py --server.address 0.0.0.0 --server.port 8501 --server.maxUploadSize 500
