@echo off
echo ========================================
echo    Spanish Vocabulary Generator Setup
echo ========================================
echo.

echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://python.org
    pause
    exit /b 1
)

echo Python found! Checking version...
python -c "import sys; print('Python version:', sys.version)"
echo.

echo Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo ERROR: Failed to create virtual environment
    pause
    exit /b 1
)

echo Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment
    pause
    exit /b 1
)

echo Installing dependencies...
pip install --upgrade pip
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo Downloading Spanish language model...
python -m spacy download es_core_news_sm
if errorlevel 1 (
    echo WARNING: Failed to download spaCy model
    echo You can try downloading it manually later
)

echo.
echo ========================================
echo           Setup Complete!
echo ========================================
echo.
echo To run the application:
echo 1. Activate the virtual environment: venv\Scripts\activate.bat
echo 2. Run: streamlit run app.py
echo.
echo Note: Make sure FFmpeg is installed and in your PATH
echo Download from: https://ffmpeg.org/download.html
echo.
pause
