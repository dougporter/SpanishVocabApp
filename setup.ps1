# Spanish Vocabulary Generator Setup Script
# Run this script in PowerShell as Administrator if needed

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "    Spanish Vocabulary Generator Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check Python installation
Write-Host "Checking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "Python found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "ERROR: Python is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Python 3.8+ from https://python.org" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# Check Python version
Write-Host "Checking Python version..." -ForegroundColor Yellow
try {
    $version = python -c "import sys; print(f'Python {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}')" 2>&1
    Write-Host $version -ForegroundColor Green
} catch {
    Write-Host "WARNING: Could not determine exact Python version" -ForegroundColor Yellow
}

Write-Host ""

# Create virtual environment
Write-Host "Creating virtual environment..." -ForegroundColor Yellow
try {
    python -m venv venv
    Write-Host "Virtual environment created successfully!" -ForegroundColor Green
} catch {
    Write-Host "ERROR: Failed to create virtual environment" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# Activate virtual environment
Write-Host "Activating virtual environment..." -ForegroundColor Yellow
try {
    & ".\venv\Scripts\Activate.ps1"
    Write-Host "Virtual environment activated!" -ForegroundColor Green
} catch {
    Write-Host "ERROR: Failed to activate virtual environment" -ForegroundColor Red
    Write-Host "You may need to run: Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

# Upgrade pip
Write-Host "Upgrading pip..." -ForegroundColor Yellow
try {
    python -m pip install --upgrade pip
    Write-Host "Pip upgraded successfully!" -ForegroundColor Green
} catch {
    Write-Host "WARNING: Failed to upgrade pip, continuing..." -ForegroundColor Yellow
}

# Install dependencies
Write-Host "Installing dependencies..." -ForegroundColor Yellow
try {
    pip install -r requirements.txt
    Write-Host "Dependencies installed successfully!" -ForegroundColor Green
} catch {
    Write-Host "ERROR: Failed to install dependencies" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# Download spaCy model
Write-Host "Downloading Spanish language model..." -ForegroundColor Yellow
try {
    python -m spacy download es_core_news_sm
    Write-Host "Spanish language model downloaded successfully!" -ForegroundColor Green
} catch {
    Write-Host "WARNING: Failed to download spaCy model" -ForegroundColor Yellow
    Write-Host "You can try downloading it manually later with: python -m spacy download es_core_news_sm" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "           Setup Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

Write-Host "To run the application:" -ForegroundColor White
Write-Host "1. Activate the virtual environment: .\venv\Scripts\Activate.ps1" -ForegroundColor Cyan
Write-Host "2. Run: streamlit run app.py" -ForegroundColor Cyan
Write-Host ""

Write-Host "Note: Make sure FFmpeg is installed and in your PATH" -ForegroundColor Yellow
Write-Host "Download from: https://ffmpeg.org/download.html" -ForegroundColor Yellow
Write-Host ""

# Check if FFmpeg is available
Write-Host "Checking FFmpeg installation..." -ForegroundColor Yellow
try {
    $ffmpegVersion = ffmpeg -version 2>&1 | Select-Object -First 1
    Write-Host "FFmpeg found: $ffmpegVersion" -ForegroundColor Green
} catch {
    Write-Host "WARNING: FFmpeg not found in PATH" -ForegroundColor Red
    Write-Host "Please install FFmpeg and add it to your PATH" -ForegroundColor Red
}

Write-Host ""
Read-Host "Press Enter to exit"
