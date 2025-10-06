@echo off
echo 🚀 Starting Background Remover Gemini Pro...
echo =============================================

:: Check if Python is available
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python not found! Please install Python 3.8+ first.
    echo https://www.python.org/downloads/
    pause
    exit /b 1
)

:: Check if required packages are installed
echo 🔍 Checking dependencies...

python -c "import google.generativeai" >nul 2>&1
if %errorlevel% neq 0 (
    echo ⚠️  Installing Gemini AI dependencies...
    pip install -r requirements_gemini.txt
    if %errorlevel% neq 0 (
        echo ❌ Failed to install dependencies!
        echo Please run: pip install -r requirements_gemini.txt
        pause
        exit /b 1
    )
)

:: Start the application
echo ✅ Dependencies OK - Launching Gemini Pro...
echo.
echo 🤖 Background Remover Gemini Pro v4.0
echo    AI-Enhanced DTF Printing Tool
echo.
echo 💡 Features:
echo    • Intelligent image analysis
echo    • Smart processing recommendations  
echo    • Business insights & analytics
echo    • Auto-model selection
echo.

python bg_remover_gemini_pro.py

if %errorlevel% neq 0 (
    echo.
    echo ❌ Application crashed! Trying fallback...
    echo 🔄 Starting simplified version...
    python bg_remover_pro_simplified.py
    
    if %errorlevel% neq 0 (
        echo ❌ Fallback failed! Starting basic version...
        python bg_remover_gui.py
    )
)

echo.
echo 👋 Application closed. Press any key to exit...
pause >nul