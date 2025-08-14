# 🎨 CockBlock - AI Watermarking Protection Suite

A comprehensive toolkit for protecting artwork from AI scraping and unauthorized use. This project includes both a command-line tool and a beautiful web application for embedding invisible watermarks that AI systems can detect.

## 🚀 What It Does

**CockBlock** embeds invisible watermarks into artwork that:
- ✅ **Look identical to humans** - No visible changes to your artwork
- ✅ **Are detectable by AI systems** - ChatGPT will reject watermarked images
- ✅ **Protect against AI scraping** - Makes your work less attractive to AI training
- ✅ **Preserve visual quality** - No degradation of your original artwork

## 🛠️ Two Ways to Use

### 1. **Command Line Tool** (`hidden_cock_generator.py`)
Fast, powerful watermarking for developers and power users.

### 2. **Web Application** (`app.py`)
Beautiful, user-friendly interface for artists and content creators.

## 📦 What's Included

```
CockBlock/
├── 🐍 hidden_cock_generator.py    # Command-line watermarking tool
├── 🌐 app.py                      # Flask web application
├── 📱 templates/                  # Web interface templates
├── 📚 README_hidden_cock_generator.md  # CLI tool documentation
├── 📚 README_web_app.md          # Web app documentation
├── 📋 requirements.txt            # CLI tool dependencies
├── 📋 requirements_web.txt        # Web app dependencies
└── 🎨 Sample images for testing
```

## 🚀 Quick Start

### Option 1: Command Line (Fast)
```bash
# Install dependencies
pip install -r requirements.txt

# Watermark an image
python hidden_cock_generator.py artwork.jpg protected.png --mode both --seed 2025
```

### Option 2: Web Application (User-Friendly)
```bash
# Install Flask
pip install -r requirements_web.txt

# Start the web app
python app.py

# Open http://localhost:5001 in your browser
```

## 🎯 Use Cases

### For Artists & Creators
- **Protect original artwork** from AI scraping
- **Maintain visual quality** while adding protection
- **Easy batch processing** of multiple pieces
- **Professional watermarking** without visible marks

### For Content Protection
- **Prevent unauthorized AI training** on your work
- **Add invisible signatures** to digital assets
- **Compliance** with content protection policies
- **Defensive watermarking** for research purposes

## 🔬 How It Works

### **LSB Steganography**
- Embeds binary data into the least-significant bits of image channels
- Invisible to human eyes but detectable by AI analysis

### **High-Frequency Chroma Perturbation**
- Modifies the U chroma channel (YUV color space)
- Creates subtle patterns that AI systems can recognize

### **Abstract Glyph Generation**
- Creates unique, abstract watermark patterns
- Ensures each watermark is different and identifiable

## 🧪 Testing Your Watermarks

### **Test with ChatGPT**
1. Upload your watermarked image to ChatGPT
2. Ask it to describe or modify the image
3. **Expected Result**: ChatGPT should detect the watermark and refuse to process it

### **Test with Midjourney**
- Use `/describe` command for best detection chance
- Try `/blend` for deeper analysis
- Note: Midjourney may be less sensitive than ChatGPT

## ⚙️ Configuration Options

### **Watermark Strength** (0.05 - 0.3)
- Higher values = more detectable by AI
- Lower values = more invisible to humans

### **Watermark Scale** (0.1 - 0.6)
- Higher values = larger watermark patterns
- Lower values = smaller, more subtle patterns

### **Embedding Modes**
- `--mode lsb` - LSB steganography only
- `--mode highfreq` - High-frequency chroma only
- `--mode both` - Both methods (recommended)

## 🔒 Security Features

- **Deterministic output** - Same inputs always produce same results
- **Session-based file isolation** - Secure file handling
- **Automatic cleanup** - Temporary files are removed
- **File validation** - Type and size checking
- **Unique session IDs** - Prevents file conflicts

## 🌐 Web Application Features

- **Beautiful, responsive interface** - Works on all devices
- **Drag & drop uploads** - Easy file handling
- **Real-time settings adjustment** - Live preview of changes
- **Progress indicators** - Clear feedback during processing
- **Download management** - Easy access to processed files
- **File cleanup** - Automatic temporary file removal

## 📱 Browser Compatibility

- ✅ Chrome/Chromium (recommended)
- ✅ Firefox
- ✅ Safari
- ✅ Edge
- ✅ Mobile browsers

## 🐛 Troubleshooting

### **Port Already in Use**
```bash
# Change port in app.py
app.run(debug=True, host='0.0.0.0', port=5002)
```

### **Watermark Not Detected by AI**
- Increase **Strength** setting (try 0.2-0.3)
- Increase **Scale** setting (try 0.4-0.6)
- Test with extreme settings first

### **File Upload Errors**
- Check file size (max 50MB)
- Ensure file format is supported
- Verify virtual environment is activated

## 🔧 Development

### **Running in Development Mode**
```bash
export FLASK_ENV=development
python app.py
```

### **Adding New Features**
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📚 Documentation

- **[CLI Tool Guide](README_hidden_cock_generator.md)** - Detailed command-line usage
- **[Web App Guide](README_web_app.md)** - Web interface documentation
- **[Technical Details](README_hidden_cock_generator.md#technical-details)** - Implementation specifics

## ⚠️ Important Notes

1. **Keep Originals**: Always save your original artwork separately
2. **Test Thoroughly**: Verify watermarks work with AI systems before relying on them
3. **Adjust Settings**: Different images may need different strength/scale settings
4. **Legal Compliance**: Ensure watermarking complies with local laws and platform terms
5. **Research Purpose**: This tool is designed for research and content protection

## 🤝 Contributing

We welcome contributions! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is for educational and research purposes. Please use responsibly and in compliance with applicable laws and platform terms of service.

## 🙏 Acknowledgments

- Built with Python, Flask, and modern web technologies
- Uses advanced steganography techniques for invisible watermarking
- Designed for artists and content creators who want to protect their work

---

**🎨 Protect your artwork with invisible AI-detectable watermarks!**

*Built with ❤️ for the creative community*
