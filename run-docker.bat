@echo off
REM DTF Background Remover - Docker Launcher Script for Windows

echo 🎨 DTF Background Removal Tool - Docker Launcher
echo ==================================================

REM Check if Docker is running
docker info >nul 2>&1
if errorlevel 1 (
    echo ❌ Docker is not running. Please start Docker Desktop first.
    pause
    exit /b 1
)

REM Create directories if they don't exist
if not exist "input_images" mkdir input_images
if not exist "output_images" mkdir output_images
if not exist "config" mkdir config

REM Check for environment file
if not exist ".env" (
    echo ⚠️  No .env file found. Creating template...
    (
        echo # Google Cloud Project ^(Recommended^)
        echo GCP_PROJECT_ID=your-project-id
        echo GCP_CREDENTIALS_PATH=/app/config/gcp-credentials.json
        echo.
        echo # Remove.bg API ^(Backup^)
        echo REMOVEBG_API_KEY=your-removebg-api-key
        echo.
        echo # Application Settings
        echo DEFAULT_PAPER_SIZE=A4
        echo DEFAULT_DPI=300
        echo DEFAULT_COLOR_MODE=RGB
    ) > .env
    echo 📝 Please edit .env file with your API credentials
    echo    Then run this script again.
    pause
    exit /b 0
)

REM Menu selection
echo.
echo Choose how to run DTF Background Remover:
echo 1^) 📦 Batch Processing Mode ^(Recommended for Windows^)
echo 2^) 🔧 Interactive Shell ^(for debugging^)
echo 3^) 🚀 Build Docker Image
echo.
set /p choice="Enter choice (1-3): "

if "%choice%"=="1" (
    echo 📦 Starting batch processing mode...
    echo 📁 Put your images in .\input_images\
    echo 📤 Results will be in .\output_images\
    
    docker-compose up dtf-batch-processor
) else if "%choice%"=="2" (
    echo 🔧 Starting interactive shell...
    docker-compose run --rm dtf-background-remover cmd
) else if "%choice%"=="3" (
    echo 🚀 Building Docker image...
    docker build -t dtf-bg-remover .
    echo ✅ Build complete! Use option 1 to run.
) else (
    echo ❌ Invalid choice. Please run the script again.
    pause
    exit /b 1
)

echo.
echo 🎉 DTF Background Remover Docker session complete!
pause