# Quick Start Script for Multi-Agent News Pipeline

Write-Host "`n==============================================================" -ForegroundColor Cyan
Write-Host "   Multi-Agent News Pipeline - Quick Start" -ForegroundColor Cyan
Write-Host "==============================================================`n" -ForegroundColor Cyan

# Check Python installation
Write-Host "Checking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version
    Write-Host "✓ $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ Python is not installed!" -ForegroundColor Red
    Write-Host "  Please install Python 3.8+ from https://www.python.org/`n" -ForegroundColor Yellow
    exit 1
}

# Check Node.js installation
Write-Host "Checking Node.js installation..." -ForegroundColor Yellow
try {
    $nodeVersion = node --version
    Write-Host "✓ Node.js $nodeVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ Node.js is not installed!" -ForegroundColor Red
    Write-Host "  Please install Node.js from https://nodejs.org/`n" -ForegroundColor Yellow
    exit 1
}

# Check .env file
Write-Host "Checking configuration..." -ForegroundColor Yellow
if (Test-Path ".env") {
    Write-Host "✓ Configuration file found" -ForegroundColor Green
} else {
    Write-Host "✗ .env file not found!" -ForegroundColor Red
    Write-Host "  Please create .env file with your Azure OpenAI credentials`n" -ForegroundColor Yellow
    exit 1
}

Write-Host "`n--------------------------------------------------------------" -ForegroundColor Gray

# Install dependencies
Write-Host "`nInstalling dependencies..." -ForegroundColor Yellow

# Python dependencies
Write-Host "  • Installing Python packages..." -ForegroundColor Cyan
pip install -q -r requirements.txt 2>$null
if ($LASTEXITCODE -eq 0) {
    Write-Host "    ✓ Python packages installed" -ForegroundColor Green
} else {
    Write-Host "    ! Some Python packages may need attention" -ForegroundColor Yellow
}

# Node.js dependencies
Write-Host "  • Installing Node.js packages..." -ForegroundColor Cyan
cd frontend
npm install --silent 2>$null
cd ..
if ($LASTEXITCODE -eq 0) {
    Write-Host "    ✓ Node.js packages installed" -ForegroundColor Green
} else {
    Write-Host "    ! Some Node.js packages may need attention" -ForegroundColor Yellow
}

Write-Host "`n--------------------------------------------------------------" -ForegroundColor Gray
Write-Host "`nStarting servers...`n" -ForegroundColor Yellow

# Start Flask backend
Write-Host "  📡 Starting Flask Backend (Port 5000)..." -ForegroundColor Cyan
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PWD'; python app.py" -WindowStyle Normal

Start-Sleep -Seconds 2

# Start React frontend
Write-Host "  ⚛️  Starting React Frontend (Port 3000)..." -ForegroundColor Cyan
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PWD\frontend'; npm start" -WindowStyle Normal

Write-Host "`n==============================================================" -ForegroundColor Green
Write-Host "   🚀 Servers Started Successfully!" -ForegroundColor Green
Write-Host "==============================================================`n" -ForegroundColor Green

Write-Host "  Backend API:  " -NoNewline -ForegroundColor White
Write-Host "http://localhost:5000" -ForegroundColor Cyan

Write-Host "  Frontend UI:  " -NoNewline -ForegroundColor White
Write-Host "http://localhost:3000" -ForegroundColor Cyan

Write-Host "`n--------------------------------------------------------------" -ForegroundColor Gray
Write-Host "`n  The browser will open automatically in a few seconds..." -ForegroundColor Yellow
Write-Host "  Close the server windows or press Ctrl+C to stop`n" -ForegroundColor Gray
Write-Host "==============================================================`n" -ForegroundColor Cyan
