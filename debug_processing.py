#!/usr/bin/env python3
"""
Test script to debug image saving issues
"""

import os
import sys
from pathlib import Path
from PIL import Image
import tkinter as tk

def test_basic_image_processing():
    """Test basic image processing without the full app"""
    print("🔍 Testing basic image processing...")
    
    # Check if we have any test images
    test_folders = ['input_images', 'test_images', 'demo_images_ai']
    test_image = None
    
    for folder in test_folders:
        if os.path.exists(folder):
            for file in os.listdir(folder):
                if file.lower().endswith(('.png', '.jpg', '.jpeg')):
                    test_image = os.path.join(folder, file)
                    break
            if test_image:
                break
    
    if not test_image:
        print("❌ No test images found in input_images, test_images, or demo_images_ai folders")
        return False
    
    print(f"📷 Using test image: {test_image}")
    
    # Test 1: Basic PIL operations
    try:
        print("📋 Test 1: Basic PIL image loading...")
        image = Image.open(test_image)
        print(f"✅ Image loaded: {image.size}, mode: {image.mode}")
        
        # Test saving to output folder
        output_folder = Path('output_images')
        output_folder.mkdir(exist_ok=True)
        
        test_output = output_folder / "test_basic.png"
        image.save(test_output, format='PNG')
        print(f"✅ Basic save successful: {test_output}")
        
    except Exception as e:
        print(f"❌ Basic PIL test failed: {e}")
        return False
    
    # Test 2: Background removal
    try:
        print("📋 Test 2: Background removal...")
        from rembg import remove
        
        with open(test_image, 'rb') as input_file:
            input_data = input_file.read()
        
        output_data = remove(input_data)
        output_image = Image.open(io.BytesIO(output_data))
        
        test_output = output_folder / "test_rembg.png"
        output_image.save(test_output, format='PNG')
        print(f"✅ Background removal successful: {test_output}")
        
    except Exception as e:
        print(f"❌ Background removal test failed: {e}")
        return False
    
    # Test 3: Check output folder
    print("📋 Test 3: Checking output folder...")
    if output_folder.exists():
        files = list(output_folder.glob('*'))
        print(f"✅ Output folder exists with {len(files)} files:")
        for file in files:
            print(f"   📄 {file.name} ({file.stat().st_size} bytes)")
    else:
        print(f"❌ Output folder doesn't exist: {output_folder}")
        return False
    
    print("🎉 All basic tests passed!")
    return True

def test_app_components():
    """Test app-specific components"""
    print("\n🔍 Testing app components...")
    
    try:
        # Test importing the main class
        print("📋 Test 1: Importing main class...")
        sys.path.append('.')
        from bg_remover_gemini_pro import BackgroundRemoverGeminiPro
        print("✅ Main class imported successfully")
        
        # Test creating minimal instance
        print("📋 Test 2: Creating minimal app instance...")
        root = tk.Tk()
        root.withdraw()  # Hide window for testing
        
        # Create app instance
        app = BackgroundRemoverGeminiPro(root)
        print("✅ App instance created successfully")
        
        # Test processing method exists
        if hasattr(app, 'process_single_image_enhanced'):
            print("✅ Processing method exists")
        else:
            print("❌ Processing method missing")
            
        # Test output settings
        if hasattr(app, 'output_settings'):
            print("✅ Output settings exist")
        else:
            print("❌ Output settings missing")
            
        root.destroy()
        
    except Exception as e:
        print(f"❌ App component test failed: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    return True

if __name__ == "__main__":
    print("🚀 DTF Background Remover - Debug Test")
    print("=" * 50)
    
    # Import required modules
    try:
        import io
        print("✅ Required modules available")
    except ImportError as e:
        print(f"❌ Missing required module: {e}")
        sys.exit(1)
    
    # Run tests
    basic_ok = test_basic_image_processing()
    app_ok = test_app_components()
    
    print(f"\n📊 Test Results:")
    print(f"   Basic Processing: {'✅ PASS' if basic_ok else '❌ FAIL'}")
    print(f"   App Components: {'✅ PASS' if app_ok else '❌ FAIL'}")
    
    if basic_ok and app_ok:
        print("\n🎯 All tests passed! The issue might be in the UI workflow.")
        print("Try processing an image through the app and check the output_images folder.")
    else:
        print("\n⚠️  Some tests failed. Check the errors above.")