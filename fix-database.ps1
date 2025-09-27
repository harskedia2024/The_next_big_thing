# Fix Database Script
Write-Host "Fixing database and running migrations..." -ForegroundColor Green

# Delete old database
if (Test-Path "backend\db.sqlite3") {
    Remove-Item "backend\db.sqlite3" -Force
    Write-Host "Deleted old database" -ForegroundColor Yellow
}

# Navigate to backend directory
Set-Location backend

# Run migrations
Write-Host "Creating migrations..." -ForegroundColor Cyan
& "..\.venv\Scripts\python.exe" manage.py makemigrations

Write-Host "Applying migrations..." -ForegroundColor Cyan
& "..\.venv\Scripts\python.exe" manage.py migrate

# Create superuser
Write-Host "Creating superuser..." -ForegroundColor Cyan
$createUserScript = @"
from accounts.models import User
User.objects.create_superuser('admin@celebratepro.com', 'admin', 'admin123')
print('Superuser created successfully')
"@

$createUserScript | & "..\.venv\Scripts\python.exe" manage.py shell

Write-Host "Database setup complete!" -ForegroundColor Green
Write-Host "You can now start the servers with: .\start-website.bat" -ForegroundColor Cyan

# Return to root directory
Set-Location ..
