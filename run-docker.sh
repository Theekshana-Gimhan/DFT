#!/bin/bash

# DTF Background Remover - Docker Launcher Script

echo "🎨 DTF Background Removal Tool - Docker Launcher"
echo "=================================================="

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker is not running. Please start Docker first."
    exit 1
fi

# Create directories if they don't exist
mkdir -p input_images output_images config

# Check for environment file
if [ ! -f ".env" ]; then
    echo "⚠️  No .env file found. Creating template..."
    cat > .env << EOF
# Google Cloud Project (Recommended)
GCP_PROJECT_ID=your-project-id
GCP_CREDENTIALS_PATH=/app/config/gcp-credentials.json

# Remove.bg API (Backup)
REMOVEBG_API_KEY=your-removebg-api-key

# Application Settings
DEFAULT_PAPER_SIZE=A4
DEFAULT_DPI=300
DEFAULT_COLOR_MODE=RGB
EOF
    echo "📝 Please edit .env file with your API credentials"
    echo "   Then run this script again."
    exit 0
fi

# Menu selection
echo ""
echo "Choose how to run DTF Background Remover:"
echo "1) 🖥️  GUI Mode (Linux/Mac with X11)"
echo "2) 📦 Batch Processing Mode (Headless)"
echo "3) 🔧 Interactive Shell (for debugging)"
echo "4) 🚀 Build Docker Image"
echo ""
read -p "Enter choice (1-4): " choice

case $choice in
    1)
        echo "🖥️  Starting GUI mode..."
        echo "📁 Put your images in ./input_images/"
        echo "📤 Results will be in ./output_images/"
        
        # Enable X11 forwarding
        xhost +local:docker
        
        docker-compose up dtf-background-remover
        ;;
    2)
        echo "📦 Starting batch processing mode..."
        echo "📁 Put your images in ./input_images/"
        echo "📤 Results will be in ./output_images/"
        
        docker-compose up dtf-batch-processor
        ;;
    3)
        echo "🔧 Starting interactive shell..."
        docker-compose run --rm dtf-background-remover bash
        ;;
    4)
        echo "🚀 Building Docker image..."
        docker build -t dtf-bg-remover .
        echo "✅ Build complete! Use option 1 or 2 to run."
        ;;
    *)
        echo "❌ Invalid choice. Please run the script again."
        exit 1
        ;;
esac

echo ""
echo "🎉 DTF Background Remover Docker session complete!"