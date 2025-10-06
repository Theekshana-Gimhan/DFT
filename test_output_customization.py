import os
import sys
from PIL import Image
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Add the current directory to the path
sys.path.append(os.path.dirname(__file__))

# Import our application to test the methods
try:
    from bg_remover_gemini_pro import BackgroundRemoverGeminiPro
    
    # Create a test instance
    app = BackgroundRemoverGeminiPro()
    
    # Create a test image
    test_image = Image.new('RGBA', (800, 600), (255, 0, 0, 255))  # Red image
    
    print("Testing output customization...")
    
    # Set some test variables
    app.selected_paper_size = 'A4'
    app.selected_resolution = 300
    
    # Test the customization
    try:
        result = app.apply_output_customization(test_image)
        print("✅ Output customization test passed!")
        print(f"Original size: {test_image.size}")
        print(f"Result size: {result.size}")
        
        # Save test result
        output_path = os.path.join(app.output_folder, "test_customization.png")
        result.save(output_path)
        print(f"Test image saved to: {output_path}")
        
    except Exception as e:
        print(f"❌ Output customization test failed: {e}")
        import traceback
        traceback.print_exc()
        
except ImportError as e:
    print(f"❌ Failed to import app: {e}")
    print("This is expected if the app is currently running.")
except Exception as e:
    print(f"❌ Test failed: {e}")
    import traceback
    traceback.print_exc()