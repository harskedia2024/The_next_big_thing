@echo off
echo Quick Database Fix
echo.

cd backend
echo Deleting old database...
if exist db.sqlite3 del db.sqlite3

echo Running makemigrations...
..\.venv\Scripts\python.exe manage.py makemigrations --noinput

echo Running migrate...
..\.venv\Scripts\python.exe manage.py migrate --noinput

echo Creating superuser...
echo from accounts.models import User; User.objects.create_superuser('admin@celebratepro.com', 'admin', 'admin123') | ..\.venv\Scripts\python.exe manage.py shell

echo.
echo Database fixed! Now starting servers...
cd ..

echo Starting Django...
start "Django" cmd /k "cd backend && ..\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000"

timeout /t 3 /nobreak > nul

echo Starting React...
start "React" cmd /k "cd frontend && \"C:\Program Files\nodejs\node.exe\" \"node_modules\vite\bin\vite.js\" --host 127.0.0.1 --port 5173"

echo.
echo Both servers are starting!
echo Django: http://127.0.0.1:8000/
echo React: http://127.0.0.1:5173/
echo.
echo Login credentials:
echo Email: admin@celebratepro.com
echo Password: admin123
echo.
pause
