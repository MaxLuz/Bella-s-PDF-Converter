@echo off
REM Poppler Installation Script for Windows
REM This script helps install poppler for pdf2image

echo ========================================
echo Poppler Installation for PDF Converter
echo ========================================
echo.

echo Installing poppler using conda (recommended method)...
echo.

REM Check if conda is available
conda --version >nul 2>&1
if errorlevel 1 (
    echo Conda not found. Trying alternative installation method...
    echo.
    echo Please download poppler manually:
    echo 1. Go to: https://github.com/oschwartz10612/poppler-windows/releases/
    echo 2. Download the latest poppler-xx.xx.x_x64.zip
    echo 3. Extract it to C:\poppler
    echo 4. Add C:\poppler\bin to your system PATH
    echo.
    echo After installation, restart your command prompt and try again.
    pause
    exit /b 1
)

echo Installing poppler via conda...
conda install -c conda-forge poppler -y

if errorlevel 1 (
    echo.
    echo Conda installation failed. Trying pip installation...
    pip install poppler-utils
) else (
    echo.
    echo Poppler installed successfully!
    echo You can now use the PDF converter.
)

echo.
pause
