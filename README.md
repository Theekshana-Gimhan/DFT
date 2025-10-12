# 🎨 Professional DTF Background Removal Tool

**AI-Powered Background Removal with Professional Output Customization**

This tool combines the power of Google Gemini AI and Remove.bg API to provide professional-grade background removal specifically designed for DTF (Direct-to-Film) printing businesses.

## ✨ **Key Features**

### 🤖 **Dual AI Processing**
- **Google Gemini AI**: Advanced image analysis and background removal
- **Remove.bg API**: Professional-grade backup processing
- **Automatic Fallback**: Seamlessly switches between services for best results

### 🎯 **Professional Output**
- **Custom Paper Sizes**: A3, A4, A5, A6, Letter, Legal, Custom dimensions
- **Print Resolutions**: 72-1200 DPI for any printing requirement
- **Color Modes**: RGB (web), CMYK (professional printing), Grayscale
- **Multiple Formats**: PNG, JPG, TIFF, PDF

### � **Smart Workflow**
- **Post-Processing Customization**: Remove backgrounds first, then customize output
- **Batch Processing**: Handle multiple images efficiently
- **Individual Customization**: Fine-tune specific images as needed
- **Quality Preview**: See results before applying print formatting

## � **Quick Start Guide**

### **1. Setup (One-time)**

#### Install Python
1. Download Python 3.8+ from [python.org](https://www.python.org/downloads/)
2. **Important**: Check "Add Python to PATH" during installation

#### Install Dependencies
```bash
pip install -r requirements.txt
```

#### Configure APIs
1. **Google Cloud Platform** (Recommended):
   - Create project at [Google Cloud Console](https://console.cloud.google.com/)
   - Enable Vertex AI API
   - Create service account and download credentials JSON
   - Place credentials as `gcp-credentials-dtf-printing-business-2024.json`

2. **Remove.bg API** (Backup):
   - Get free API key at [remove.bg](https://www.remove.bg/api)
   - 50 free images per month

### **2. Launch Application**

#### Windows
```bash
python bg_remover_gemini_pro.py
```

#### Quick Launcher (Windows)
Double-click `start_gemini_pro.bat`

## 📸 **How to Use**

### **Workflow 1: Background Removal with Optional Customization**

#### **Step 1: Upload Images**
- Drag and drop images into the application
- Or use "📁 Add Files" button
- Supports: JPG, JPEG, PNG, WEBP, BMP

#### **Step 2: Remove Backgrounds**
- Click "🚀 PROCESS WITH AI"
- Images are processed using Google Gemini AI
- Automatic fallback to Remove.bg if needed
- Progress shown in real-time

#### **Step 3: Customize Output (Optional)**
- Click "🎨 CUSTOMIZE OUTPUT" (enabled after processing)
- Choose paper size, resolution, color mode
- Right-click individual images for specific customization
- Perfect for professional printing requirements

#### **Step 4: Save Results**
- Processed images saved to `output_images/` folder
- Files named with `_processed.png` suffix
- Customized versions get `_customized` suffix

### **Workflow 2: Standalone Image Customization (NEW!)**

#### **No Background Removal - Just Customize!**
- Perfect for images that already have transparent backgrounds
- Great for resizing, reformatting, or converting color modes
- Ideal for batch converting to print-ready formats

#### **Step 1: Select Images**
- In the "� Standalone Image Customization" section
- Click "📂 Select Images" 
- Choose any images you want to customize

#### **Step 2: Set Output Settings**
- Choose paper size (A3/A4/A5/A6/Letter/Legal/Custom)
- Set resolution (72-1200 DPI)
- Select color mode (RGB/CMYK/Grayscale)
- Pick format (PNG/JPG/TIFF/PDF)

#### **Step 3: Customize**
- Click "🎨 CUSTOMIZE IMAGES"
- Watch progress in real-time

#### **Step 4: Get Results**
- Customized images saved to `customized_images/` folder
- Files named with `_customized` suffix
- Click "📁 Open Customized Folder" to view results

## �🎯 **Perfect for DTF Printing**

### **Professional Features**
- **Dual Workflow**: Background removal OR standalone customization
- **CMYK Color Mode**: Professional printing standard
- **300 DPI Resolution**: Print-quality output
- **Custom Dimensions**: Exact sizes for your printers
- **Transparent Backgrounds**: Required for DTF transfers
- **Separate Output Folders**: Organized file management

### **Business Benefits**
- **Quality Control**: Preview before customizing
- **Batch Efficiency**: Process multiple designs quickly
- **Multiple Formats**: Web and print versions from same source
- **Flexible Workflows**: Background removal and customization independent
- **Cost Effective**: 50 free Remove.bg images + unlimited Gemini AI
   - Navigate to the folder containing these files
   - Hold `Shift` and right-click in an empty space
   - Select "Open PowerShell window here" or "Open command window here"

## 🛠️ **Technical Details**

### **System Requirements**
- Python 3.8 or higher
- 4GB RAM minimum (8GB recommended for large batches)
- Internet connection for AI processing
- Windows, macOS, or Linux

### **Dependencies**
- `google-cloud-aiplatform`: Google Gemini AI integration
- `Pillow`: Image processing and manipulation
- `requests`: API communication
- `tkinter`: Graphical user interface (included with Python)

### **File Structure**
```
DTF-Background-Remover/
├── bg_remover_gemini_pro.py          # Main application
├── requirements.txt                   # Python dependencies  
├── start_gemini_pro.bat              # Windows launcher
├── .env                              # Environment variables (create this)
├── gcp-credentials-*.json            # Google Cloud credentials
├── input_images/                     # Your source images
└── output_images/                    # Processed results
    ├── *_processed.png              # Background removed
    └── *_customized.png             # Print-ready files
```

## � **Configuration**

### **Environment Variables (.env file)**
Create a `.env` file in the project root:
```
# Google Cloud Project (Recommended)
GCP_PROJECT_ID=your-project-id
GCP_CREDENTIALS_PATH=gcp-credentials-your-project.json

# Remove.bg API (Backup)
REMOVEBG_API_KEY=your-removebg-api-key

# Application Settings
DEFAULT_PAPER_SIZE=A4
DEFAULT_DPI=300
DEFAULT_COLOR_MODE=RGB
```

### **API Credits & Costs**
- **Google Gemini AI**: Pay-per-use, very affordable for small batches
- **Remove.bg**: 50 free images/month, then $0.20/image
- **Recommended**: Start with Remove.bg free tier, upgrade to Gemini for volume

## 🎯 **Use Cases**

### **DTF Printing Business**
- Remove backgrounds from customer designs
- Standardize output formats for printers
- Batch process orders efficiently
- Quality control before printing

### **E-commerce**
- Product photos with transparent backgrounds
- Multiple format variants (web/print)
- Consistent sizing across catalogs

### **Graphic Design**
- Quick background removal for design elements
- Prepare graphics for various layouts
- Export in multiple professional formats

## 🆘 **Troubleshooting**

### **Common Issues**
1. **"No module named..." error**: Run `pip install -r requirements.txt`
2. **GCP authentication failed**: Check credentials file path and permissions
3. **Remove.bg quota exceeded**: Check your API usage at remove.bg dashboard
4. **Images not processing**: Ensure supported formats (JPG, PNG, WEBP, BMP)

### **Performance Tips**
- Process images in smaller batches for better stability
- Use JPEG for source images to save upload time
- Close other applications during large batch processing
- Check internet connection stability for cloud processing

## � **Support**

For issues or questions:
1. Check the troubleshooting section above
2. Review API documentation for Google Cloud/Remove.bg
3. Open an issue on GitHub with error details and log files

## � **License**

This project is licensed under the MIT License - see the LICENSE file for details.

---

🎨 **Perfect for DTF printing businesses who need professional, transparent backgrounds!** 🚀

### Execute the Background Removal

1. **Open Command Prompt/PowerShell in the tool folder:**
   - Hold `Shift` and right-click in the folder containing `process_images.py`
   - Select "Open PowerShell window here" or "Open command window here"

2. **Run the script:**
   ```
   python process_images.py
   ```

3. **Watch the magic happen:**
   - The tool will show you which file it's currently processing
   - Processing time depends on image size (usually 3-10 seconds per image)
   - A progress counter shows how many images are complete

4. **Check your results:**
   - All processed images will be saved in the `output_images` folder
   - Files are saved as `.png` format with transparent backgrounds
   - Original filenames are preserved (e.g., `design1.jpg` becomes `design1.png`)

---

## 📊 Example Output

When you run the tool, you'll see something like this:

```
============================================================
🎨 Automated Batch Image Background Remover
   Perfect for DTF Printing Preparation
============================================================

📁 Setting up folders...
   Input folder: input_images
   Output folder: output_images

🔍 Scanning for images...
   Found 15 image(s) to process

🚀 Starting background removal...

[1/15] Processing: tshirt_design1.jpg...
   ✅ Saved as: tshirt_design1.png (4.2s)

[2/15] Processing: logo_design.png...
   ✅ Saved as: logo_design.png (3.8s)

... (continues for all images)

============================================================
📊 PROCESSING COMPLETE!
============================================================
✅ Successfully processed: 15 images
📂 Output saved to: output_images

Your images are now ready for DTF printing! 🎉
All backgrounds have been removed and saved as PNG files with transparency.
```

---

## 🔧 Troubleshooting

### Common Issues and Solutions

**Problem: "python is not recognized"**
- **Solution:** Python isn't installed correctly. Reinstall Python and make sure to check "Add Python to PATH"

**Problem: "No module named 'rembg'"**
- **Solution:** Run `pip install -r requirements.txt` in the tool folder

**Problem: "No images found"**
- **Solution:** Make sure your images are in the `input_images` folder and are `.jpg`, `.jpeg`, or `.png` files

**Problem: Script runs but no output**
- **Solution:** Check that the `output_images` folder was created and contains your processed files

**Problem: "Permission denied" error**
- **Solution:** Make sure the files aren't open in another program and you have write permissions to the folder

### Getting Help

If you encounter any issues:
1. Make sure you followed all setup steps exactly
2. Check that your images are in the correct format
3. Ensure Python and packages are installed properly
4. Try running with just one test image first

---

## 💡 Tips for Best Results

- **Image Quality:** Higher resolution images work better
- **File Size:** Very large images (>10MB) will take longer to process
- **Batch Processing:** You can process hundreds of images at once
- **File Names:** Avoid special characters in filenames for best compatibility
- **DTF Printing:** The transparent PNG files are perfect for DTF transfer printing

---

## 📝 Technical Details

- **Python Version:** Requires Python 3.8 or newer
- **Main Library:** Uses `rembg` with AI models for background removal
- **Output Format:** PNG files with alpha transparency
- **Processing:** Each image is processed individually with progress feedback
- **Safety:** Original files in `input_images` are never modified

---

*Ready to create professional designs for your T-shirt printing business? Just follow the steps above and you'll be removing backgrounds like a pro! 🎉*