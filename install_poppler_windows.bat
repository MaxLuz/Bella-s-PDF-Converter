@echo off
REM Poppler Installation Script for Windows
REM This script downloads and installs Poppler for pdf2image

echo ========================================
echo Poppler Installation for PDF Converter
echo ========================================
echo.

REM Check if running as administrator
net session >nul 2>&1
if errorlevel 1 (
    echo WARNING: This script should be run as Administrator for best results.
    echo If installation fails, try running as Administrator.
    echo.
)

echo Step 1: Creating Poppler directory...
if not exist "C:\poppler" mkdir "C:\poppler"

echo Step 2: Downloading Poppler...
echo This may take a few minutes depending on your internet connection.
echo.

REM Download Poppler using PowerShell
powershell -Command "& {[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12; Invoke-WebRequest -Uri 'https://github.com/oschwartz10612/poppler-windows/releases/download/v23.08.0-0/Release-23.08.0-0.zip' -OutFile 'C:\poppler\poppler.zip'}"

if not exist "C:\poppler\poppler.zip" (
    echo ERROR: Failed to download Poppler.
    echo Please download manually from: https://github.com/oschwartz10612/poppler-windows/releases/
    echo Extract to C:\poppler and add C:\poppler\bin to your PATH
    pause
    exit /b 1
)

echo Step 3: Extracting Poppler...
powershell -Command "Expand-Archive -Path 'C:\poppler\poppler.zip' -DestinationPath 'C:\poppler' -Force"

echo Step 4: Setting up PATH...
echo Adding C:\poppler\bin to system PATH...

REM Add to user PATH
for /f "tokens=2*" %%A in ('reg query "HKCU\Environment" /v PATH 2^>nul') do set "userpath=%%B"
if not defined userpath set "userpath="
echo %userpath% | find /i "C:\poppler\bin" >nul
if errorlevel 1 (
    reg add "HKCU\Environment" /v PATH /t REG_EXPAND_SZ /d "%userpath%;C:\poppler\bin" /f >nul
    echo Added to user PATH.
) else (
    echo Already in user PATH.
)

REM Add to system PATH (requires admin)
reg query "HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\Environment" /v PATH >nul 2>&1
if not errorlevel 1 (
    for /f "tokens=2*" %%A in ('reg query "HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\Environment" /v PATH 2^>nul') do set "systempath=%%B"
    if not defined systempath set "systempath="
    echo %systempath% | find /i "C:\poppler\bin" >nul
    if errorlevel 1 (
        reg add "HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\Environment" /v PATH /t REG_EXPAND_SZ /d "%systempath%;C:\poppler\bin" /f >nul
        echo Added to system PATH.
    ) else (
        echo Already in system PATH.
    )
) else (
    echo Could not add to system PATH (requires Administrator privileges).
    echo You may need to add C:\poppler\bin to your PATH manually.
)

echo Step 5: Testing installation...
echo Testing if poppler is accessible...

REM Test poppler
"C:\poppler\bin\pdftoppm.exe" -h >nul 2>&1
if errorlevel 1 (
    echo WARNING: Poppler installation may not be complete.
    echo Please restart your command prompt and try again.
) else (
    echo SUCCESS: Poppler is working!
)

echo.
echo ========================================
echo Installation Complete!
echo ========================================
echo.
echo Poppler has been installed to: C:\poppler
echo.
echo IMPORTANT: You need to restart your command prompt or IDE
echo for the PATH changes to take effect.
echo.
echo After restarting, test with:
echo   python test_converter.py
echo.
pause
