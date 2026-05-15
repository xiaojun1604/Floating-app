@echo off
echo ========================================
echo   VPN Float App Build Script
echo ========================================
echo.

cd /d "%~dp0..\src"

echo [1/3] Checking PyInstaller...
pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo [Installing PyInstaller...]
    pip install pyinstaller
)

echo.
echo [2/3] Building exe...
pyinstaller VPNFloatApp.spec --clean

echo.
echo [3/3] Build complete!
echo.
echo exe location: src\dist\VPNFloatApp.exe
echo.
pause
