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
if exist venv (
    echo Virtual environment already exists, removing old one...
    rmdir /s /q venv
)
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
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
if errorlevel 1 (
    echo WARNING: Some dependencies failed to install
    echo This might be due to version conflicts
    echo Trying to install essential packages individually...
    python -m pip install streamlit pandas plotly deep-translator spacy requests beautifulsoup4 openpyxl
)

echo Downloading Spanish language model...
python -m spacy download es_core_news_lg
if errorlevel 1 (
    echo WARNING: Failed to download spaCy model
    echo You can try downloading it manually later with:
    echo python -m spacy download es_core_news_lg
)

echo.
echo ========================================
echo           Setup Complete!
echo ========================================
echo.
echo To run the application:
echo 1. Activate the virtual environment: venv\Scripts\activate.bat
echo 2. Run: python -m streamlit run app.py
echo.
echo Note: Make sure FFmpeg is installed and in your PATH
echo Download from: https://ffmpeg.org/download.html
echo.
pause
