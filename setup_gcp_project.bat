@echo off
REM GCP Project Setup for DTF Printing Tool - Windows Launcher
REM This batch file automates the GCP project creation and API key generation

setlocal enabledelayedexpansion

echo ===============================================
echo  GCP Project Setup for DTF Printing Tool
echo ===============================================
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.6+ from https://python.org
    pause
    exit /b 1
)

REM Check if gcloud CLI is available
gcloud version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Google Cloud CLI is not installed or not in PATH
    echo.
    echo Please install Google Cloud CLI:
    echo https://cloud.google.com/sdk/docs/install
    echo.
    echo After installation, authenticate with:
    echo gcloud auth login
    echo.
    pause
    exit /b 1
)

echo [INFO] Prerequisites check passed
echo.

REM Check for command line arguments
if "%1"=="" (
    echo No arguments provided. Starting interactive mode...
    echo.
    python setup_gcp_project.py --interactive
) else if "%1"=="--help" (
    python setup_gcp_project.py --help
) else if "%1"=="--test" (
    python setup_gcp_project.py --test-only
) else (
    python setup_gcp_project.py %*
)

if errorlevel 1 (
    echo.
    echo [ERROR] Setup failed. Please check the error messages above.
    pause
    exit /b 1
)

echo.
echo [SUCCESS] GCP project setup completed!
echo.
echo You can now run your DTF tool with Gemini AI integration:
echo python bg_remover_gemini_pro.py
echo.
pause