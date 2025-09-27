@echo off
echo ========================================
echo CelebratePro Final Fix
echo ========================================
echo.

echo Step 1: Setting PowerShell execution policy...
powershell -Command "Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser -Force"

echo Step 2: Stopping any running processes...
taskkill /f /im python.exe /t > nul 2>&1
taskkill /f /im node.exe /t > nul 2>&1
timeout /t 2 /nobreak > nul

echo Step 3: Deleting old database and migrations...
if exist "backend\db.sqlite3" del "backend\db.sqlite3"
if exist "backend\accounts\migrations" rmdir /s /q "backend\accounts\migrations"
if exist "backend\planning\migrations" rmdir /s /q "backend\planning\migrations"
if exist "backend\catalog\migrations" rmdir /s /q "backend\catalog\migrations"

echo Step 4: Activating virtual environment and creating migrations...
cd backend
call ..\.venv\Scripts\activate.bat
python manage.py makemigrations accounts --noinput
python manage.py makemigrations planning --noinput
python manage.py makemigrations catalog --noinput

echo Step 5: Applying migrations...
python manage.py migrate --noinput

echo Step 6: Creating superuser...
echo from accounts.models import User; User.objects.create_superuser('admin@celebratepro.com', 'admin123', first_name='Admin', last_name='User', email_id='admin@celebratepro.com') | python manage.py shell

echo Step 7: Adding sample countries...
echo from accounts.models import Country; Country.objects.get_or_create(country='United States'); Country.objects.get_or_create(country='Canada'); Country.objects.get_or_create(country='United Kingdom'); Country.objects.get_or_create(country='India'); Country.objects.get_or_create(country='Australia') | python manage.py shell

cd ..

echo Step 8: Installing frontend dependencies...
cd frontend
call npm install
cd ..

echo.
echo ========================================
echo Starting Servers...
echo ========================================
echo.

echo Starting Django Backend...
start "Django Backend" cmd /k "cd /d %~dp0backend && call ..\.venv\Scripts\activate.bat && python manage.py runserver 127.0.0.1:8000"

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
echo Admin Panel: http://127.0.0.1:8000/admin/
echo.
echo Login credentials:
echo Email: admin@celebratepro.com
echo Password: admin123
echo.
echo Press any key to exit...
pause > nul