@echo off
REM Quick Start Script for Windows Users

echo ========================================
echo. AI News Intelligence Engine - Setup
echo ========================================
echo.

REM Create virtual environment
echo Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo Virtual environment creation failed
    goto error
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
python -m pip install -r requirements.txt
if errorlevel 1 (
    echo Failed to install dependencies
    goto error
)

REM Download NLTK data
echo Downloading NLTK data...
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"

echo.
echo ========================================
echo. Setup Complete!
echo ========================================
echo.
echo Next: Run with command:
echo   streamlit run app.py
echo.
goto end

:error
echo Setup failed. Please check the error messages above.
exit /b 1

:end
