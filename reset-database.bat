@echo off
echo Resetting database and running migrations...

cd backend

echo Deleting old database...
if exist db.sqlite3 del db.sqlite3

echo Running migrations...
..\.venv\Scripts\python.exe manage.py makemigrations
..\.venv\Scripts\python.exe manage.py migrate

echo Creating superuser...
echo from accounts.models import User; User.objects.create_superuser('admin@celebratepro.com', 'admin', 'admin123') | ..\.venv\Scripts\python.exe manage.py shell

echo Database reset complete!
pause
