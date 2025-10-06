# GCP Setup Quick Reference

## 🚀 Quick Start Commands

### Prerequisites Check
```bash
python setup_gcp_project.py --test-only
```

### Interactive Setup (Recommended)
```bash
# Windows
setup_gcp_project.bat

# Linux/macOS
./setup_gcp_project.sh

# Direct Python
python setup_gcp_project.py --interactive
```

### Command Line Setup
```bash
# Auto-generated project ID
python setup_gcp_project.py --project-name "My DTF Business"

# Custom project ID
python setup_gcp_project.py --project-name "DTF Print Shop" --project-id "dtf-shop-2024"
```

## 📋 Prerequisites

1. **Google Cloud CLI**: https://cloud.google.com/sdk/docs/install
2. **Python 3.6+**: https://python.org
3. **Google Cloud Account** with billing enabled
4. **Authentication**: `gcloud auth login`

## 🔧 What Gets Created

- ✅ New GCP Project
- ✅ Enabled APIs (AI Platform, Generative AI, etc.)
- ✅ Service Account with proper roles
- ✅ API Key file (`gcp-credentials-*.json`)
- ✅ Environment configuration (`.env`)
- ✅ Billing account linkage

## 🔒 Security Files (Keep Private!)

- `gcp-credentials-*.json` - Service account key
- `.env` - Environment configuration

**Never commit these to version control!**

## 📞 Need Help?

See `GCP_SETUP_GUIDE.md` for detailed documentation and troubleshooting.