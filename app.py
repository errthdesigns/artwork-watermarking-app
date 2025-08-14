#!/usr/bin/env python3
"""
Artwork Watermarking Web Application
A Flask app that allows users to upload artwork and watermark images,
then creates invisible watermarks using the CockBlock tool.
"""

from flask import Flask, render_template, request, redirect, url_for, flash, send_file
import os
import uuid
from werkzeug.utils import secure_filename
import subprocess
import tempfile
from pathlib import Path
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Change this in production

# Configuration
UPLOAD_FOLDER = 'uploads'
PROCESSED_FOLDER = 'processed'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'tiff', 'webp'}
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50MB

# Create directories if they don't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(PROCESSED_FOLDER, exist_ok=True)

def allowed_file(filename):
    """Check if file extension is allowed."""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def process_watermark(artwork_path, watermark_path, output_path, strength=0.15, scale=0.35):
    """Process artwork with watermark using CockBlock tool."""
    try:
        # Run the CockBlock tool
        cmd = [
            'python', 'hidden_cock_generator.py',
            artwork_path,
            output_path,
            '--mode', 'both',
            '--seed', '2025',
            '--mask_scale', str(scale),
            '--hf_strength', str(strength),
            '--spread', '1',
            '--jitter', '0'
        ]
        
        logger.info(f"Running command: {' '.join(cmd)}")
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        
        logger.info("Watermark processing completed successfully")
        return True, result.stdout
        
    except subprocess.CalledProcessError as e:
        logger.error(f"Watermark processing failed: {e}")
        return False, f"Error: {e.stderr}"

@app.route('/')
def index():
    """Main page."""
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_files():
    """Handle file uploads and watermark processing."""
    try:
        # Check if files were uploaded
        if 'artwork' not in request.files or 'watermark' not in request.files:
            flash('Both artwork and watermark files are required', 'error')
            return redirect(url_for('index'))
        
        artwork_file = request.files['artwork']
        watermark_file = request.files['watermark']
        
        # Check if files were selected
        if artwork_file.filename == '' or watermark_file.filename == '':
            flash('Please select both artwork and watermark files', 'error')
            return redirect(url_for('index'))
        
        # Validate files
        if not (allowed_file(artwork_file.filename) and allowed_file(watermark_file.filename)):
            flash('Invalid file type. Please use: PNG, JPG, JPEG, GIF, BMP, TIFF, WEBP', 'error')
            return redirect(url_for('index'))
        
        # Check file sizes
        artwork_file.seek(0, 2)  # Seek to end
        artwork_size = artwork_file.tell()
        artwork_file.seek(0)  # Reset to beginning
        
        watermark_file.seek(0, 2)
        watermark_size = watermark_file.tell()
        watermark_file.seek(0)
        
        if artwork_size > MAX_FILE_SIZE or watermark_size > MAX_FILE_SIZE:
            flash('File size too large. Maximum size is 50MB', 'error')
            return redirect(url_for('index'))
        
        # Generate unique filenames
        session_id = str(uuid.uuid4())
        artwork_ext = Path(artwork_file.filename).suffix
        watermark_ext = Path(watermark_file.filename).suffix
        
        artwork_filename = f"artwork_{session_id}{artwork_ext}"
        watermark_filename = f"watermark_{session_id}{watermark_ext}"
        output_filename = f"watermarked_{session_id}.png"
        
        # Save uploaded files
        artwork_path = os.path.join(UPLOAD_FOLDER, artwork_filename)
        watermark_path = os.path.join(UPLOAD_FOLDER, watermark_filename)
        output_path = os.path.join(PROCESSED_FOLDER, output_filename)
        
        artwork_file.save(artwork_path)
        watermark_file.save(watermark_path)
        
        # Get watermark strength and scale from form
        strength = float(request.form.get('strength', 0.15))
        scale = float(request.form.get('scale', 0.35))
        
        # Process watermark
        success, message = process_watermark(artwork_path, watermark_path, output_path, strength, scale)
        
        if success:
            # Create download links
            download_data = {
                'watermarked_image': output_filename,
                'session_id': session_id,
                'message': 'Watermark applied successfully! The watermarked image is invisible to human eyes but detectable by AI systems.'
            }
            return render_template('result.html', **download_data)
        else:
            flash(f'Watermark processing failed: {message}', 'error')
            return redirect(url_for('index'))
            
    except Exception as e:
        logger.error(f"Upload error: {e}")
        flash(f'An error occurred: {str(e)}', 'error')
        return redirect(url_for('index'))

@app.route('/download/<filename>')
def download_file(filename):
    """Download processed files."""
    try:
        file_path = os.path.join(PROCESSED_FOLDER, filename)
        if os.path.exists(file_path):
            return send_file(file_path, as_attachment=True)
        else:
            flash('File not found', 'error')
            return redirect(url_for('index'))
    except Exception as e:
        flash(f'Download error: {str(e)}', 'error')
        return redirect(url_for('index'))

@app.route('/cleanup/<session_id>')
def cleanup_files(session_id):
    """Clean up uploaded and processed files for a session."""
    try:
        # Find and delete files for this session
        for folder in [UPLOAD_FOLDER, PROCESSED_FOLDER]:
            for filename in os.listdir(folder):
                if session_id in filename:
                    file_path = os.path.join(folder, filename)
                    os.remove(file_path)
                    logger.info(f"Deleted: {file_path}")
        
        flash('Files cleaned up successfully', 'success')
        return redirect(url_for('index'))
        
    except Exception as e:
        logger.error(f"Cleanup error: {e}")
        flash(f'Cleanup error: {str(e)}', 'error')
        return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)
