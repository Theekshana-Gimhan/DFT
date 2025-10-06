import os
from PIL import Image
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)

# Define the paper sizes and color modes
output_settings = {
    'paper_sizes': {
        'A3': (3508, 4961),
        'A4': (2480, 3508),
        'A5': (1748, 2480),
        'A6': (1240, 1748),
        'Letter': (2550, 3300),
        'Legal': (2550, 4200),
        'Custom': None,
        'Original': None
    },
    'color_modes': {
        'RGB (Digital)': 'RGB',
        'CMYK (Print)': 'CMYK',
        'Grayscale': 'L'
    }
}

def resize_to_paper_size(image, paper_size='A4'):
    """Test resize function"""
    try:
        if paper_size == 'Original':
            return image
            
        paper_size_data = output_settings['paper_sizes'][paper_size]
        if paper_size_data is None:
            return image
        target_width, target_height = paper_size_data
        
        # Calculate scaling to fit within target size while maintaining aspect ratio
        original_width, original_height = image.size
        width_ratio = target_width / original_width
        height_ratio = target_height / original_height
        
        # Use the smaller ratio to ensure image fits within bounds
        scale_ratio = min(width_ratio, height_ratio)
        
        new_width = int(original_width * scale_ratio)
        new_height = int(original_height * scale_ratio)
        
        # Resize the image
        resized_image = image.resize((new_width, new_height), Image.Resampling.LANCZOS)
        
        # Create new image with target size and center the resized image
        final_image = Image.new('RGBA', (target_width, target_height), (0, 0, 0, 0))
        
        # Center the image
        x_offset = (target_width - new_width) // 2
        y_offset = (target_height - new_height) // 2
        
        final_image.paste(resized_image, (x_offset, y_offset), resized_image)
        
        return final_image
        
    except Exception as e:
        print(f"Failed to resize to paper size: {e}")
        return image

def convert_color_mode(image, color_mode='RGB (Digital)'):
    """Test color mode conversion"""
    try:
        target_mode = output_settings['color_modes'][color_mode]
        
        if image.mode == target_mode:
            return image
        
        if target_mode == 'CMYK':
            # Convert to CMYK for print
            if image.mode == 'RGBA':
                # Handle transparency by compositing on white background first
                background = Image.new('RGB', image.size, (255, 255, 255))
                background.paste(image, mask=image.split()[-1])
                image = background
            return image.convert('CMYK')
        
        elif target_mode == 'L':
            # Convert to grayscale
            if image.mode == 'RGBA':
                # Convert RGB to grayscale but keep alpha
                rgb_image = Image.new('RGB', image.size, (255, 255, 255))
                rgb_image.paste(image, mask=image.split()[-1])
                gray_image = rgb_image.convert('L')
                # Create new RGBA with grayscale values
                gray_rgba = Image.new('RGBA', image.size)
                gray_rgba.paste(gray_image)
                gray_rgba.putalpha(image.split()[-1])
                return gray_rgba
            else:
                return image.convert('L')
        
        elif target_mode == 'RGB':
            if image.mode == 'RGBA':
                return image  # Keep RGBA
            return image.convert('RGB')
        
        return image
        
    except Exception as e:
        print(f"Failed to convert color mode: {e}")
        return image

def test_output_customization():
    """Test the output customization functions"""
    print("Testing output customization functions...")
    
    # Create a test image
    test_image = Image.new('RGBA', (800, 600), (255, 0, 0, 255))  # Red image
    print(f"Original image size: {test_image.size}")
    print(f"Original image mode: {test_image.mode}")
    
    # Test paper size resize
    print("\n1. Testing paper size resize to A4...")
    resized = resize_to_paper_size(test_image, 'A4')
    print(f"A4 resized size: {resized.size}")
    
    # Test color mode conversion
    print("\n2. Testing RGB color mode...")
    rgb_image = convert_color_mode(resized, 'RGB (Digital)')
    print(f"RGB mode: {rgb_image.mode}")
    
    print("\n3. Testing CMYK color mode...")
    cmyk_image = convert_color_mode(resized, 'CMYK (Print)')
    print(f"CMYK mode: {cmyk_image.mode}")
    
    print("\n4. Testing Grayscale color mode...")
    gray_image = convert_color_mode(resized, 'Grayscale')
    print(f"Grayscale mode: {gray_image.mode}")
    
    # Save test results
    output_folder = "output_images"
    os.makedirs(output_folder, exist_ok=True)
    
    resized.save(os.path.join(output_folder, "test_a4_resize.png"))
    rgb_image.save(os.path.join(output_folder, "test_rgb.png"))
    cmyk_image.save(os.path.join(output_folder, "test_cmyk.tiff"))
    gray_image.save(os.path.join(output_folder, "test_grayscale.png"))
    
    print(f"\n✅ All tests completed! Check {output_folder} folder for results.")

if __name__ == "__main__":
    test_output_customization()