@echo off
REM PDF to PowerPoint Converter - Windows Batch Script
REM This script provides an easy way to run the converter on Windows

echo ========================================
echo PDF to PowerPoint Converter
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

REM Check if input folder is provided
if "%~1"=="" (
    echo Usage: convert_pdfs.bat "path\to\pdf\folder" [output_folder] [dpi]
    echo.
    echo Examples:
    echo   convert_pdfs.bat "C:\Users\Username\Documents\PDFs"
    echo   convert_pdfs.bat "C:\Users\Username\Documents\PDFs" "C:\Output" 600
    echo.
    set /p input_folder="Enter path to PDF folder: "
    if "!input_folder!"=="" (
        echo No folder specified. Exiting.
        pause
        exit /b 1
    )
) else (
    set input_folder=%~1
)

REM Set output folder (second parameter or default)
if "%~2"=="" (
    set output_folder=
) else (
    set output_folder=-o "%~2"
)

REM Set DPI (third parameter or default)
if "%~3"=="" (
    set dpi=300
) else (
    set dpi=%~3
)

echo Input folder: %input_folder%
if not "%output_folder%"=="" echo Output folder: %~2
echo DPI: %dpi%
echo.

REM Check if input folder exists
if not exist "%input_folder%" (
    echo ERROR: Input folder does not exist: %input_folder%
    pause
    exit /b 1
)

REM Install dependencies if needed
echo Checking dependencies...
pip install -r requirements.txt >nul 2>&1

REM Run the converter
echo Starting conversion...
echo.
python pdf_to_pptx_converter.py "%input_folder%" %output_folder% --dpi %dpi%

echo.
echo Conversion complete! Check the output folder for your PowerPoint files.
echo.
pause
