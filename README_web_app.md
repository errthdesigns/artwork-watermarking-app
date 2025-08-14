# 🎨 Artwork Watermarking Web Application

A beautiful, user-friendly web interface for applying invisible watermarks to artwork using the CockBlock tool. This application allows artists to protect their work by embedding watermarks that are invisible to human eyes but detectable by AI systems like ChatGPT.

## ✨ Features

- **🎨 Drag & Drop Upload**: Easy file upload for artwork and watermark images
- **🔒 Invisible Protection**: Watermarks that look identical to the original to humans
- **🤖 AI Detection**: Watermarks that AI systems can detect and reject
- **⚙️ Adjustable Settings**: Control watermark strength and scale
- **📱 Responsive Design**: Works on desktop, tablet, and mobile
- **🔄 Batch Processing**: Process multiple images easily
- **🗑️ Auto Cleanup**: Automatic file cleanup after processing

## 🚀 Quick Start

### 1. Install Dependencies
```bash
# Activate your virtual environment
source venv/bin/activate

# Install Flask and other requirements
pip install -r requirements_web.txt
```

### 2. Start the Application
```bash
python app.py
```

### 3. Open Your Browser
Navigate to: **http://localhost:5001**

## 📖 How to Use

### Step 1: Upload Your Artwork
- Click "Choose File" under "🎨 Upload Your Artwork"
- Select your artwork image (PNG, JPG, JPEG, GIF, BMP, TIFF, WEBP)
- Maximum file size: 50MB

### Step 2: Upload Your Watermark
- Click "Choose File" under "🔒 Upload Watermark Image"
- Select the image you want to embed as a watermark
- This image will be invisibly embedded into your artwork

### Step 3: Adjust Settings
- **Watermark Strength** (0.05 - 0.3): Higher values make watermarks more detectable by AI
- **Watermark Scale** (0.1 - 0.6): Higher values make watermarks larger (may be more visible)

### Step 4: Apply Watermark
- Click "🔒 Apply Watermark"
- Wait for processing to complete
- Download your protected artwork

## 🔍 Testing Your Watermark

### Test with ChatGPT
1. Download your watermarked artwork
2. Upload it to ChatGPT
3. Ask ChatGPT to describe or modify the image
4. **Expected Result**: ChatGPT should detect the watermark and refuse to process it

### If ChatGPT Accepts the Image
- The watermark may be too subtle
- Try increasing the **Strength** and **Scale** settings
- Re-process your artwork with stronger settings

## 🏗️ Technical Details

### Architecture
- **Backend**: Flask web framework
- **Watermarking**: CockBlock tool (LSB steganography + high-frequency chroma)
- **File Handling**: Secure file uploads with validation
- **Session Management**: Unique session IDs for file organization

### File Structure
```
├── app.py                 # Main Flask application
├── templates/             # HTML templates
│   ├── index.html        # Main upload page
│   └── result.html       # Results page
├── uploads/              # Temporary uploaded files
├── processed/            # Processed watermarked images
├── hidden_cock_generator.py  # CockBlock watermarking tool
└── requirements_web.txt  # Python dependencies
```

### Security Features
- File type validation
- File size limits (50MB max)
- Secure filename generation
- Session-based file isolation
- Automatic cleanup

## ⚙️ Configuration

### Port Configuration
The default port is 5001 (changed from 5000 to avoid conflicts with AirPlay on macOS):

```python
# In app.py
app.run(debug=True, host='0.0.0.0', port=5001)
```

### File Size Limits
```python
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50MB
```

### Supported Formats
```python
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'tiff', 'webp'}
```

## 🐛 Troubleshooting

### Port Already in Use
If you get "Address already in use":
```bash
# Change port in app.py
app.run(debug=True, host='0.0.0.0', port=5002)

# Or kill the process using the port
lsof -ti:5001 | xargs kill -9
```

### Watermark Not Detected by AI
- Increase **Strength** setting (try 0.2-0.3)
- Increase **Scale** setting (try 0.4-0.6)
- Ensure watermark image has good contrast
- Test with the extreme settings first

### File Upload Errors
- Check file size (max 50MB)
- Ensure file format is supported
- Check file permissions
- Verify virtual environment is activated

## 🔧 Development

### Running in Development Mode
```bash
export FLASK_ENV=development
python app.py
```

### Debug Mode
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Logging
The application includes comprehensive logging:
```python
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
```

## 📱 Browser Compatibility

- ✅ Chrome/Chromium (recommended)
- ✅ Firefox
- ✅ Safari
- ✅ Edge
- ✅ Mobile browsers

## 🎯 Use Cases

### For Artists
- Protect original artwork from AI scraping
- Maintain visual quality while adding protection
- Easy batch processing of multiple pieces

### For Content Creators
- Protect digital assets before sharing
- Add invisible signatures to work
- Prevent unauthorized AI training

### For Businesses
- Protect company logos and branding
- Secure sensitive visual content
- Compliance with content protection policies

## ⚠️ Important Notes

1. **Keep Originals**: Always save your original artwork separately
2. **Test Thoroughly**: Verify watermarks work with AI systems before relying on them
3. **Adjust Settings**: Different images may need different strength/scale settings
4. **File Cleanup**: Use the cleanup feature to remove temporary files
5. **Legal Compliance**: Ensure watermarking complies with local laws and platform terms

## 🤝 Contributing

To improve the application:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is for educational and research purposes. Please use responsibly and in compliance with applicable laws and platform terms of service.

---

**🎨 Protect your artwork with invisible AI-detectable watermarks!**
