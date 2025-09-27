@echo off
echo ========================================
echo CelebratePro Database Migration Fix
echo ========================================
echo.

echo Step 1: Stopping any running processes...
taskkill /f /im python.exe /t > nul 2>&1
taskkill /f /im node.exe /t > nul 2>&1
timeout /t 2 /nobreak > nul

echo Step 2: Deleting old database and migrations...
if exist "backend\db.sqlite3" del "backend\db.sqlite3"
if exist "backend\accounts\migrations" rmdir /s /q "backend\accounts\migrations"
if exist "backend\planning\migrations" rmdir /s /q "backend\planning\migrations"
if exist "backend\catalog\migrations" rmdir /s /q "backend\catalog\migrations"

echo Step 3: Creating fresh migrations...
cd backend
..\.venv\Scripts\python.exe manage.py makemigrations accounts --noinput
..\.venv\Scripts\python.exe manage.py makemigrations planning --noinput
..\.venv\Scripts\python.exe manage.py makemigrations catalog --noinput

echo Step 4: Applying migrations...
..\.venv\Scripts\python.exe manage.py migrate --noinput

echo Step 5: Creating superuser...
echo from accounts.models import User; User.objects.create_superuser('admin@celebratepro.com', 'admin', 'admin123') | ..\.venv\Scripts\python.exe manage.py shell

echo Step 6: Adding sample countries...
echo from accounts.models import Country; Country.objects.get_or_create(country='United States'); Country.objects.get_or_create(country='Canada'); Country.objects.get_or_create(country='United Kingdom'); Country.objects.get_or_create(country='India'); Country.objects.get_or_create(country='Australia') | ..\.venv\Scripts\python.exe manage.py shell

cd ..

echo.
echo ========================================
echo SUCCESS! Database is ready!
echo ========================================
echo.
echo Now starting servers...
echo.

echo Starting Django Backend...
start "Django Backend" cmd /k "cd /d %~dp0backend && ..\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000"

timeout /t 5 /nobreak > nul

echo Starting React Frontend...
start "React Frontend" cmd /k "cd /d %~dp0frontend && npm run dev"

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
