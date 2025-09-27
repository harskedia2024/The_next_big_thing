@echo off
echo Starting CelebratePro Servers...
echo.

echo Starting Django Backend...
start "Django Backend" cmd /k "cd /d %~dp0backend && .\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000"

timeout /t 5 /nobreak > nul

echo Starting React Frontend...
start "React Frontend" cmd /k "cd /d %~dp0frontend && npm run dev"

echo.
echo ========================================
echo Servers are starting...
echo ========================================
echo.
echo Django Backend: http://127.0.0.1:8000/
echo React Frontend: http://127.0.0.1:5173/
echo.
echo Admin Login:
echo Email: admin@celebratepro.com
echo Password: admin123
echo.
echo Press any key to exit...
pause > nul