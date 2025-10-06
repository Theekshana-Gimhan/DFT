#!/usr/bin/env python3
"""
API Setup Tool for DTF Background Remover
=========================================

Quick setup tool for Remove.bg and Clipdrop API keys
"""

import json
import os
from pathlib import Path

def setup_removebg_api():
    """Setup Remove.bg API key"""
    print("🌟 Remove.bg API Setup")
    print("=" * 40)
    print("Remove.bg provides Canva-quality background removal!")
    print("Get your API key from: https://www.remove.bg/api")
    print("Free plan: 50 images/month, Paid plans available")
    print()
    
    api_key = input("Enter your Remove.bg API key: ").strip()
    
    if api_key:
        # Save to settings file
        settings = {'api_key': api_key}
        with open('removebg_settings.json', 'w') as f:
            json.dump(settings, f, indent=2)
        
        # Also add to .env file
        env_line = f"REMOVEBG_API_KEY={api_key}\n"
        
        env_path = Path('.env')
        if env_path.exists():
            with open(env_path, 'r') as f:
                lines = f.readlines()
            
            # Remove existing line if present
            lines = [line for line in lines if not line.startswith('REMOVEBG_API_KEY=')]
            lines.append(env_line)
            
            with open(env_path, 'w') as f:
                f.writelines(lines)
        else:
            with open(env_path, 'w') as f:
                f.write(env_line)
        
        print("✅ Remove.bg API key saved successfully!")
        return True
    else:
        print("❌ No API key entered")
        return False

def main():
    """Main setup function"""
    print("🚀 DTF Background Remover - Remove.bg API Setup")
    print("=" * 55)
    print("Setup Remove.bg API for Canva-quality background removal")
    print("in your DTF tool!")
    print()
    
    # Setup Remove.bg
    if setup_removebg_api():
        print(f"\n🎯 Setup Complete!")
        print(f"✅ Remove.bg API configured successfully")
        print("\nYour DTF tool now has access to Canva-quality background removal!")
        print("Restart the application to use the Remove.bg API service.")
    else:
        print(f"\n❌ Setup Failed")
        print("No API key was configured.")
        print("\nℹ️  You can still use the local AI models without API keys.")
        print("Remove.bg API provides Canva-quality results for professional use.")

if __name__ == "__main__":
    main()