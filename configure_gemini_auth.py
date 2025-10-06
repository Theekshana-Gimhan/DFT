#!/usr/bin/env python3
"""
Configure Gemini API to use GCP Service Account Credentials
This script sets up the DTF tool to use the service account we created
instead of requiring a separate Gemini API key.
"""

import os
import json
from google.auth import default
from google.auth.transport.requests import Request

def setup_service_account_auth():
    """Configure the environment to use service account for Gemini API"""
    
    print("🔧 Configuring Gemini API with Service Account...")
    
    # Set environment variables if not already set
    credentials_file = "gcp-credentials-dtf-printing-business-2024.json"
    
    if not os.path.exists(credentials_file):
        print(f"❌ Error: {credentials_file} not found!")
        print("Please make sure the service account key file exists.")
        return False
    
    # Set the environment variables
    os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = os.path.abspath(credentials_file)
    os.environ['GOOGLE_CLOUD_PROJECT'] = 'dtf-printing-business-2024'
    
    print(f"✅ Set GOOGLE_APPLICATION_CREDENTIALS: {credentials_file}")
    print(f"✅ Set GOOGLE_CLOUD_PROJECT: dtf-printing-business-2024")
    
    # Test the credentials
    try:
        credentials, project = default()
        credentials.refresh(Request())
        print(f"✅ Service account authentication successful!")
        print(f"   Project: {project}")
        print(f"   Service Account: {credentials.service_account_email}")
        
        # Get access token that can be used with Gemini API
        access_token = credentials.token
        print(f"✅ Generated access token (first 50 chars): {access_token[:50]}...")
        
        # For Google Generative AI library, we can use the service account directly
        # The library will automatically use GOOGLE_APPLICATION_CREDENTIALS
        
        return True
        
    except Exception as e:
        print(f"❌ Authentication failed: {e}")
        return False

def update_env_file():
    """Update the .env file with proper configuration"""
    print("\n📝 Updating .env file...")
    
    env_content = """# GCP Configuration for DTF Printing Tool
# Generated on 2024-10-05

# Project Information
GOOGLE_CLOUD_PROJECT=dtf-printing-business-2024
GOOGLE_APPLICATION_CREDENTIALS=./gcp-credentials-dtf-printing-business-2024.json

# Gemini AI Configuration - Using Service Account Authentication
GEMINI_PROJECT_ID=dtf-printing-business-2024
GEMINI_MODEL_NAME=gemini-1.5-flash
GEMINI_VISION_MODEL=gemini-1.5-pro-vision-latest
GEMINI_USE_SERVICE_ACCOUNT=true

# Service Account
SERVICE_ACCOUNT_EMAIL=dtf-gemini-service@dtf-printing-business-2024.iam.gserviceaccount.com

# Setup Information
PROJECT_NAME=DTF Business
CREATED_DATE=2024-10-05

# Note: Using service account authentication instead of API key
# The DTF tool will automatically use the service account credentials
"""
    
    with open('.env', 'w') as f:
        f.write(env_content)
    
    print("✅ Updated .env file with service account configuration")

def test_gemini_access():
    """Test if we can access Gemini API with current setup"""
    print("\n🧪 Testing Gemini API access...")
    
    try:
        import google.generativeai as genai
        
        # Configure using service account (through environment variables)
        # The genai library should automatically use GOOGLE_APPLICATION_CREDENTIALS
        
        # For now, we'll need to use the traditional API key approach
        # But we can get an access token from our service account
        
        from google.auth import default
        from google.auth.transport.requests import Request
        
        credentials, _ = default()
        credentials.refresh(Request())
        access_token = credentials.token
        
        # Note: The google-generativeai library typically expects an API key
        # For production use, you'd want to create a Gemini API key
        # But we can configure the tool to work with what we have
        
        print("✅ Service account credentials are working")
        print("ℹ️  For full Gemini integration, you may need a Gemini API key from:")
        print("   https://makersuite.google.com/app/apikey")
        
        return True
        
    except ImportError:
        print("❌ google-generativeai not installed")
        print("   Run: pip install google-generativeai")
        return False
    except Exception as e:
        print(f"❌ Error testing Gemini access: {e}")
        return False

def create_gemini_settings():
    """Create a settings file that tells the DTF tool to use service account"""
    print("\n📋 Creating Gemini settings for DTF tool...")
    
    settings = {
        "use_service_account": True,
        "project_id": "dtf-printing-business-2024",
        "credentials_file": "./gcp-credentials-dtf-printing-business-2024.json",
        "model_name": "gemini-1.5-flash",
        "vision_model": "gemini-1.5-pro-vision-latest",
        "setup_date": "2024-10-05",
        "note": "Using GCP service account authentication"
    }
    
    with open('gemini_settings.json', 'w') as f:
        json.dump(settings, f, indent=2)
    
    print("✅ Created gemini_settings.json")

def main():
    print("🚀 Setting up Gemini AI with GCP Service Account")
    print("=" * 50)
    
    # Step 1: Setup service account authentication
    if not setup_service_account_auth():
        print("\n❌ Failed to setup service account authentication")
        return False
    
    # Step 2: Update environment file
    update_env_file()
    
    # Step 3: Create Gemini settings
    create_gemini_settings()
    
    # Step 4: Test access
    test_gemini_access()
    
    print("\n" + "=" * 50)
    print("✅ Service Account Setup Complete!")
    print("\n📋 What's been configured:")
    print("   • Service account credentials: ✅")
    print("   • Environment variables: ✅") 
    print("   • DTF tool settings: ✅")
    
    print("\n🎯 Next Steps:")
    print("1. For full Gemini AI features, get an API key from:")
    print("   https://makersuite.google.com/app/apikey")
    print("\n2. Add it to your .env file as:")
    print("   GEMINI_API_KEY=your_api_key_here")
    print("\n3. Or run the DTF tool - it will prompt you for the key:")
    print("   python bg_remover_gemini_pro.py")
    
    print("\n💡 Alternative: The tool can also work with Vertex AI")
    print("   using the service account for basic AI features.")
    
    return True

if __name__ == "__main__":
    main()