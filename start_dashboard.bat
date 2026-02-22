@echo off
echo ====================================
echo    AI Agent Dashboard Setup
echo ====================================
echo.

echo [1/4] Checking Groq API Key...
if "%GROQ_API_KEY%"=="" (
    echo ❌ ERROR: GROQ_API_KEY environment variable not set!
    echo.
    echo Please set your Groq API key:
    echo   Windows: set GROQ_API_KEY=your_key_here
    echo   Linux/macOS: export GROQ_API_KEY=your_key_here
    echo.
    pause
    exit /b 1
)

echo ✅ Groq API Key found

echo.
echo [2/4] Starting Dashboard Backend...
cd /d "%~dp0" dashboard\backend
start /B python app.py

echo.
timeout /t 3 /nobreak >nul

echo [3/4] Starting Dashboard Frontend...
cd /d "%~dp0" dashboard\frontend
start /B npm start

echo.
echo [4/4] Dashboard URLs:
echo    Frontend: http://192.168.1.121:3001
echo    Backend:  http://192.168.1.121:5001
echo    Health:   http://192.168.1.121:5001/health
echo.
echo ====================================
echo    AI Agent Dashboard Ready!
echo ====================================
echo.
echo Press Ctrl+C to stop all services
pause >nul
