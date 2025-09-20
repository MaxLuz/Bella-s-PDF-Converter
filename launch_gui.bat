@echo off
REM PDF to PowerPoint Converter - GUI Launcher for Windows
REM This script launches the GUI version of the converter

echo ========================================
echo PDF to PowerPoint Converter - GUI
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.7+ and try again
    pause
    exit /b 1
)

REM Install dependencies if needed
echo Checking dependencies...
pip install -r requirements.txt >nul 2>&1

REM Launch the GUI
echo Starting GUI application...
python run_gui.py

pause
