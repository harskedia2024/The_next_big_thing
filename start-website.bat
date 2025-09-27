@echo off
echo Starting CelebratePro Website...
echo.

echo Starting Django Backend...
start "Django Backend" cmd /k "cd backend && ..\.venv\Scripts\python manage.py runserver 127.0.0.1:8000"

timeout /t 3 /nobreak > nul

echo Starting React Frontend...
start "React Frontend" cmd /k "cd frontend && "C:\Program Files\nodejs\node.exe" "node_modules\vite\bin\vite.js" --host 127.0.0.1 --port 5173"

echo.
echo Both servers are starting...
echo Django Backend: http://127.0.0.1:8000/
echo React Frontend: http://127.0.0.1:5173/
echo.
echo Press any key to exit...
pause > nul
