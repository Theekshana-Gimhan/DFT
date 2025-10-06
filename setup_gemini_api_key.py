#!/usr/bin/env python3
"""
Gemini API Key Setup Helper
This script helps you get and configure a Gemini API key for the DTF tool.
"""

import os
import json
import webbrowser
from pathlib import Path

def open_api_key_page():
    """Open the Gemini API key creation page"""
    print("🌐 Opening Google AI Studio to get your Gemini API key...")
    
    api_url = "https://makersuite.google.com/app/apikey"
    
    try:
        webbrowser.open(api_url)
        print(f"✅ Opened: {api_url}")
    except Exception as e:
        print(f"❌ Couldn't open browser: {e}")
        print(f"Please manually visit: {api_url}")
    
    return api_url

def get_api_key_interactively():
    """Get API key from user input"""
    print("\n📋 Please follow these steps to get your Gemini API key:")
    print("\n1. 🌐 Go to: https://makersuite.google.com/app/apikey")
    print("2. 🔑 Sign in with your Google account (same as GCP)")
    print("3. ➕ Click 'Create API key'")
    print("4. 📋 Select your GCP project: dtf-printing-business-2024")
    print("5. 📝 Copy the generated API key")
    
    print("\n" + "="*50)
    
    while True:
        api_key = input("🔑 Paste your Gemini API key here: ").strip()
        
        if not api_key:
            print("❌ Please enter a valid API key")
            continue
            
        if len(api_key) < 20:
            print("❌ API key seems too short. Please check and try again.")
            continue
            
        # Basic validation
        if not api_key.startswith('AI'):
            print("⚠️  API key doesn't start with 'AI' - are you sure this is correct?")
            confirm = input("Continue anyway? (y/N): ").strip().lower()
            if confirm not in ['y', 'yes']:
                continue
        
        return api_key

def save_api_key(api_key):
    """Save API key to various locations"""
    print("\n💾 Saving API key...")
    
    # 1. Update .env file
    env_content = f"""# GCP Configuration for DTF Printing Tool
# Generated on 2024-10-05

# Project Information
GOOGLE_CLOUD_PROJECT=dtf-printing-business-2024
GOOGLE_APPLICATION_CREDENTIALS=./gcp-credentials-dtf-printing-business-2024.json

# Gemini AI Configuration
GEMINI_API_KEY={api_key}
GEMINI_PROJECT_ID=dtf-printing-business-2024
GEMINI_MODEL_NAME=gemini-1.5-flash
GEMINI_VISION_MODEL=gemini-1.5-pro-vision-latest

# Service Account
SERVICE_ACCOUNT_EMAIL=dtf-gemini-service@dtf-printing-business-2024.iam.gserviceaccount.com

# Setup Information
PROJECT_NAME=DTF Business
CREATED_DATE=2024-10-05
"""
    
    with open('.env', 'w') as f:
        f.write(env_content)
    print("✅ Updated .env file")
    
    # 2. Create gemini_settings.json
    settings = {
        "api_key": api_key,
        "project_id": "dtf-printing-business-2024", 
        "model_name": "gemini-1.5-flash",
        "vision_model": "gemini-1.5-pro-vision-latest",
        "setup_date": "2024-10-05"
    }
    
    with open('gemini_settings.json', 'w') as f:
        json.dump(settings, f, indent=2)
    print("✅ Created gemini_settings.json")
    
    # 3. Set environment variable for current session
    os.environ['GEMINI_API_KEY'] = api_key
    print("✅ Set environment variable for current session")

def test_api_key(api_key):
    """Test if the API key works"""
    print("\n🧪 Testing API key...")
    
    try:
        import google.generativeai as genai
        
        # Configure with the API key
        genai.configure(api_key=api_key)
        
        # Try to list models to test access
        models = list(genai.list_models())
        
        if models:
            print("✅ API key is working!")
            print(f"   Found {len(models)} available models")
            
            # Show some available models
            print("\n🤖 Available models:")
            for model in models[:3]:  # Show first 3
                print(f"   • {model.name}")
            
            return True
        else:
            print("⚠️  API key works but no models found")
            return False
            
    except ImportError:
        print("❌ google-generativeai not installed")
        print("   Run: pip install google-generativeai")
        return False
    except Exception as e:
        print(f"❌ API key test failed: {e}")
        return False

def show_completion_info():
    """Show what the user can do next"""
    print("\n" + "="*50)
    print("🎉 Gemini API Setup Complete!")
    print("\n📋 What's been configured:")
    print("   • GCP Project: dtf-printing-business-2024")
    print("   • Service Account: ✅")
    print("   • Gemini API Key: ✅")
    print("   • Environment Files: ✅")
    
    print("\n🚀 Ready to use your DTF tool with AI!")
    print("\n🎯 Next steps:")
    print("1. Run your DTF tool:")
    print("   python bg_remover_gemini_pro.py")
    print("\n2. Or test with the launcher:")
    print("   python launcher.py")
    print("\n3. Check your setup:")
    print("   python test_gemini_features.py")
    
    print("\n💡 Pro Tips:")
    print("   • Keep your API key secure and private")
    print("   • Monitor usage in Google Cloud Console")
    print("   • Check billing alerts to avoid surprises")
    
    print(f"\n🔗 Useful links:")
    print(f"   • GCP Console: https://console.cloud.google.com/home/dashboard?project=dtf-printing-business-2024")
    print(f"   • API Key Management: https://makersuite.google.com/app/apikey")
    print(f"   • Billing: https://console.cloud.google.com/billing")

def main():
    print("🔑 Gemini API Key Setup for DTF Printing Tool")
    print("=" * 50)
    
    # Check if API key already exists
    existing_key = os.getenv('GEMINI_API_KEY')
    if not existing_key:
        # Check .env file
        if os.path.exists('.env'):
            with open('.env', 'r') as f:
                for line in f:
                    if line.startswith('GEMINI_API_KEY='):
                        existing_key = line.split('=', 1)[1].strip()
                        break
    
    if existing_key:
        print(f"✅ Found existing API key: {existing_key[:10]}...")
        use_existing = input("Use existing key? (Y/n): ").strip().lower()
        if use_existing in ['', 'y', 'yes']:
            if test_api_key(existing_key):
                show_completion_info()
                return True
            else:
                print("❌ Existing key doesn't work. Let's get a new one.")
    
    # Open API key page
    api_url = open_api_key_page()
    
    # Get API key from user
    api_key = get_api_key_interactively()
    
    # Save API key
    save_api_key(api_key)
    
    # Test API key
    if test_api_key(api_key):
        show_completion_info()
        return True
    else:
        print("\n❌ Setup completed but API key test failed.")
        print("You can still try running the DTF tool - it might work.")
        return False

if __name__ == "__main__":
    main()