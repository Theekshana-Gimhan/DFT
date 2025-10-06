#!/bin/bash
# GCP Project Setup for DTF Printing Tool - Unix/Linux/macOS Launcher
# This script automates the GCP project creation and API key generation

set -e  # Exit on any error

# Color codes for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

echo -e "${BLUE}===============================================${NC}"
echo -e "${BLUE} GCP Project Setup for DTF Printing Tool${NC}"
echo -e "${BLUE}===============================================${NC}"
echo

# Function to print colored messages
print_status() {
    local message="$1"
    local status="$2"
    
    case $status in
        "ERROR")
            echo -e "${RED}[ERROR]${NC} $message"
            ;;
        "SUCCESS")
            echo -e "${GREEN}[SUCCESS]${NC} $message"
            ;;
        "WARNING")
            echo -e "${YELLOW}[WARNING]${NC} $message"
            ;;
        "INFO")
            echo -e "${CYAN}[INFO]${NC} $message"
            ;;
        *)
            echo "[INFO] $message"
            ;;
    esac
}

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    if ! command -v python &> /dev/null; then
        print_status "Python is not installed or not in PATH" "ERROR"
        echo "Please install Python 3.6+ from https://python.org"
        exit 1
    else
        PYTHON_CMD="python"
    fi
else
    PYTHON_CMD="python3"
fi

# Check Python version
PYTHON_VERSION=$($PYTHON_CMD --version 2>&1 | cut -d' ' -f2)
print_status "Found Python $PYTHON_VERSION" "INFO"

# Check if gcloud CLI is available
if ! command -v gcloud &> /dev/null; then
    print_status "Google Cloud CLI is not installed or not in PATH" "ERROR"
    echo
    echo "Please install Google Cloud CLI:"
    echo "https://cloud.google.com/sdk/docs/install"
    echo
    echo "After installation, authenticate with:"
    echo "gcloud auth login"
    echo
    exit 1
fi

# Check gcloud version
GCLOUD_VERSION=$(gcloud version --format="value(Google Cloud SDK)" 2>/dev/null || echo "unknown")
print_status "Found Google Cloud CLI $GCLOUD_VERSION" "INFO"

print_status "Prerequisites check passed" "SUCCESS"
echo

# Make the script executable if it isn't already
chmod +x "$0"

# Check for command line arguments
if [ $# -eq 0 ]; then
    print_status "No arguments provided. Starting interactive mode..." "INFO"
    echo
    $PYTHON_CMD setup_gcp_project.py --interactive
elif [ "$1" = "--help" ] || [ "$1" = "-h" ]; then
    $PYTHON_CMD setup_gcp_project.py --help
elif [ "$1" = "--test" ]; then
    $PYTHON_CMD setup_gcp_project.py --test-only
else
    $PYTHON_CMD setup_gcp_project.py "$@"
fi

# Check exit status
if [ $? -eq 0 ]; then
    echo
    print_status "GCP project setup completed!" "SUCCESS"
    echo
    echo "You can now run your DTF tool with Gemini AI integration:"
    echo "$PYTHON_CMD bg_remover_gemini_pro.py"
    echo
else
    echo
    print_status "Setup failed. Please check the error messages above." "ERROR"
    exit 1
fi