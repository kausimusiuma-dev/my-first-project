@echo off
cd /d %~dp0
python -m venv .venv
call .venv\Scripts\activate.bat
pip install -r requirements.txt
if not exist .env copy .env.example .env
echo.
echo Установите FFmpeg:  winget install Gyan.FFmpeg   (и перезапустите консоль)
echo Добавьте пользователей:  python -m factory.users add ИМЯ
pause
