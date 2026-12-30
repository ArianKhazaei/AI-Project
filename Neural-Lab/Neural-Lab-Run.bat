@echo off
setlocal
title Neural Lab Launcher
cd /d "%~dp0"

echo.
echo ========================================
echo          NEURAL LAB LAUNCHER
echo ========================================
echo.

if not exist "backend\main.py" (
    echo [ERROR] Backend main.py not found.
    pause
    exit /b 1
)

if not exist "frontend\package.json" (
    echo [ERROR] Frontend package.json not found.
    pause
    exit /b 1
)

where node >nul 2>&1 || (
    echo [ERROR] Node.js is not installed.
    pause
    exit /b 1
)

where npm >nul 2>&1 || (
    echo [ERROR] npm is not installed.
    pause
    exit /b 1
)

if exist "backend\.venv\Scripts\python.exe" (
    set "PYTHON=%~dp0backend\.venv\Scripts\python.exe"
) else if exist "backend\venv\Scripts\python.exe" (
    set "PYTHON=%~dp0backend\venv\Scripts\python.exe"
) else (
    for /f "delims=" %%P in ('where python 2^>nul') do if not defined PYTHON set "PYTHON=%%P"
)

if not exist "frontend\node_modules" (
    echo [INFO] Installing frontend dependencies...
    cd /d "%~dp0frontend"
    call npm install
    if errorlevel 1 (
        echo [ERROR] npm install failed.
        pause
        exit /b 1
    )
)

echo [INFO] Starting Backend...
start "Neural Lab Backend" cmd /k "cd /d ""%~dp0backend"" && ""%PYTHON%"" -m uvicorn main:app --reload --host 127.0.0.1 --port 8000"

timeout /t 2 /nobreak >nul

echo [INFO] Starting Frontend...
start "Neural Lab Frontend" cmd /k "cd /d ""%~dp0frontend"" && npm run dev -- --host 127.0.0.1"

echo.
echo ========================================
echo Backend:  http://127.0.0.1:8000
echo API Docs: http://127.0.0.1:8000/docs
echo Frontend: http://127.0.0.1:5173
echo ========================================
echo.
echo Neural Lab launch commands submitted.
timeout /t 5 /nobreak >nul
start "" "http://127.0.0.1:5173"
pause


