# 🎨 Artwork Watermarking Web Application

A beautiful, professional web application that protects artwork with invisible watermarks detectable by AI systems. Built with Flask and the CockBlock watermarking tool.

![Flask](https://img.shields.io/badge/Flask-2.3.3-000000?style=for-the-badge&logo=flask&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.8+-blue?style=for-the-badge&logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

## ✨ Features

- **🎨 Beautiful Web Interface** - Modern, responsive design that works on all devices
- **🔒 Invisible Protection** - Watermarks that look identical to the original to humans
- **🤖 AI Detection** - Watermarks that AI systems like ChatGPT can detect and reject
- **⚙️ Adjustable Settings** - Control watermark strength and scale with intuitive sliders
- **📱 Mobile Friendly** - Works perfectly on desktop, tablet, and mobile
- **🔄 Batch Processing** - Process multiple images easily
- **🗑️ Auto Cleanup** - Automatic file cleanup after processing
- **🔐 Secure** - File validation, size limits, and session management

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/artwork-watermarking-app.git
cd artwork-watermarking-app
```

2. **Create virtual environment**
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements_web.txt
```

4. **Start the application**
```bash
python app.py
```

5. **Open your browser**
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

## 🏗️ Architecture

### Backend
- **Flask** - Lightweight web framework
- **CockBlock Tool** - Advanced watermarking using LSB steganography and high-frequency chroma
- **File Handling** - Secure uploads with validation and session management

### Frontend
- **HTML5/CSS3** - Modern, responsive design
- **JavaScript** - Interactive sliders and real-time feedback
- **Bootstrap-inspired** - Clean, professional styling

### Watermarking Technology
- **LSB Steganography** - Embeds data in least significant bits
- **High-Frequency Chroma** - Modifies color channels for AI detection
- **Abstract Glyph Generation** - Creates unique watermark patterns

## 📁 Project Structure

```
artwork-watermarking-app/
├── app.py                      # Main Flask application
├── templates/                  # HTML templates
│   ├── index.html            # Main upload interface
│   └── result.html           # Results and download page
├── hidden_cock_generator.py   # Core watermarking tool
├── requirements_web.txt       # Python dependencies
├── README.md                  # This file
├── .gitignore                # Git ignore rules
└── uploads/                  # Temporary uploaded files (auto-created)
    └── processed/            # Processed watermarked images (auto-created)
```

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

### Adding New Features
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📱 Browser Compatibility

- ✅ Chrome/Chromium (recommended)
- ✅ Firefox
- ✅ Safari
- ✅ Edge
- ✅ Mobile browsers

## 🤝 Contributing

We welcome contributions! Here's how you can help:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/amazing-feature`)
3. **Commit** your changes (`git commit -m 'Add amazing feature'`)
4. **Push** to the branch (`git push origin feature/amazing-feature`)
5. **Open** a Pull Request

### Development Setup
```bash
git clone https://github.com/yourusername/artwork-watermarking-app.git
cd artwork-watermarking-app
python3 -m venv venv
source venv/bin/activate
pip install -r requirements_web.txt
pip install -r requirements.txt  # For CockBlock tool
```

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

**Note**: This project is for educational and research purposes. Please use responsibly and in compliance with applicable laws and platform terms of service.

## 🙏 Acknowledgments

- **CockBlock Tool** - Advanced watermarking algorithms
- **Flask Community** - Excellent web framework
- **Open Source Contributors** - For the amazing tools that made this possible

## 📞 Support

If you have questions or need help:

1. **Check the documentation** - This README and inline code comments
2. **Open an issue** - Report bugs or request features
3. **Join discussions** - Share ideas and get help from the community

---

**🎨 Protect your artwork with invisible AI-detectable watermarks!**

Made with ❤️ for artists and content creators everywhere.
