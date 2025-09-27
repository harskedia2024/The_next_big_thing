@echo off
echo Simple Database Fix
echo.

echo Step 1: Deleting old database...
if exist "backend\db.sqlite3" del "backend\db.sqlite3"

echo Step 2: Creating migrations...
cd backend
..\.venv\Scripts\python.exe manage.py makemigrations --noinput

echo Step 3: Applying migrations...
..\.venv\Scripts\python.exe manage.py migrate --noinput

echo Step 4: Creating superuser...
echo from accounts.models import User; User.objects.create_superuser('admin@celebratepro.com', 'admin', 'admin123') | ..\.venv\Scripts\python.exe manage.py shell

echo.
echo Database fixed! Now starting servers...
echo.

echo Starting Django server...
start "Django Server" cmd /k "cd /d %~dp0backend && ..\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000"

timeout /t 5 /nobreak > nul

echo Starting React server...
start "React Server" cmd /k "cd /d %~dp0frontend && \"C:\Program Files\nodejs\node.exe\" \"node_modules\vite\bin\vite.js\" --host 127.0.0.1 --port 5173"

echo.
echo ========================================
echo SUCCESS! Both servers are starting...
echo ========================================
echo.
echo Django Backend: http://127.0.0.1:8000/
echo React Frontend: http://127.0.0.1:5173/
echo.
echo Login credentials:
echo Email: admin@celebratepro.com
echo Password: admin123
echo.
echo Press any key to exit...
pause > nul
