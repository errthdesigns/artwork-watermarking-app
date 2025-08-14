#!/usr/bin/env python3
"""
invisiwm - Invisible Watermarking Tool
A Python tool for embedding and extracting invisible watermarks (text or image) that survive typical edits.
"""

import argparse
import sys
import os
from pathlib import Path
import cv2
import numpy as np
from imwatermark import WatermarkEncoder, WatermarkDecoder
from cryptography.fernet import Fernet
import hashlib
import base64
from PIL import Image
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)


def password_to_key(password: str) -> bytes:
    """Convert password to Fernet key using SHA256 and base64 encoding."""
    key_bytes = hashlib.sha256(password.encode()).digest()
    return base64.urlsafe_b64encode(key_bytes)


def encrypt_text(text: str, password: str) -> bytes:
    """Encrypt text using Fernet."""
    key = password_to_key(password)
    fernet = Fernet(key)
    return fernet.encrypt(text.encode())


def decrypt_text(encrypted_bytes: bytes, password: str) -> str:
    """Decrypt text using Fernet."""
    key = password_to_key(password)
    fernet = Fernet(key)
    decrypted_bytes = fernet.decrypt(encrypted_bytes)
    return decrypted_bytes.decode()


def embed_text(input_path: str, output_path: str, text: str, seed: int = 12345, 
               strength: float = 0.8, mode: str = "dwtDct", password: str = None) -> bool:
    """
    Embed text watermark into an image.
    
    Args:
        input_path: Path to input image
        output_path: Path to output watermarked image
        text: Text to embed
        seed: Random seed for watermarking
        strength: Watermark strength (0.2-1.2)
        mode: Watermarking mode ('dwtDct' or 'dwtDctSvd')
        password: Optional password for encryption
    
    Returns:
        True if successful, False otherwise
    """
    try:
        # Read input image with OpenCV
        logger.info(f"Reading input image: {input_path}")
        img = cv2.imread(input_path)
        if img is None:
            logger.error(f"Failed to read image: {input_path}")
            return False
        
        # Convert text to bytes
        payload_bytes = text.encode()
        
        # Encrypt if password provided
        if password:
            logger.info("Encrypting payload with provided password")
            payload_bytes = encrypt_text(text, password)
        
        # Initialize watermark encoder
        logger.info(f"Initializing watermark encoder with mode: {mode}")
        encoder = WatermarkEncoder()
        encoder.set_watermark('bytes', payload_bytes)
        
        # Encode watermark
        logger.info(f"Embedding watermark with method: {mode}")
        watermarked_img = encoder.encode(img, method=mode)
        
        # Determine output format
        input_ext = Path(input_path).suffix.lower()
        output_ext = Path(output_path).suffix.lower()
        
        # Preserve original format if no extension specified
        if output_ext == '':
            output_path = str(Path(output_path).with_suffix(input_ext))
            output_ext = input_ext
        
        # Save with appropriate format and quality
        if output_ext in ['.jpg', '.jpeg']:
            # Save as JPEG with high quality
            cv2.imwrite(output_path, watermarked_img, [cv2.IMWRITE_JPEG_QUALITY, 95])
        elif output_ext == '.png':
            # Save as PNG
            cv2.imwrite(output_path, watermarked_img)
        else:
            # Default to JPEG
            output_path = str(Path(output_path).with_suffix('.jpg'))
            cv2.imwrite(output_path, watermarked_img, [cv2.IMWRITE_JPEG_QUALITY, 95])
        
        logger.info(f"Watermarked image saved: {output_path}")
        
        # Preserve EXIF if possible
        try:
            if input_ext in ['.jpg', '.jpeg', '.png']:
                with Image.open(input_path) as input_img:
                    exif_data = input_img._getexif()
                    if exif_data:
                        with Image.open(output_path) as output_img:
                            output_img.save(output_path, exif=exif_data)
                        logger.info("EXIF data preserved")
        except Exception as e:
            logger.warning(f"Could not preserve EXIF data: {e}")
        
        return True
        
    except Exception as e:
        logger.error(f"Error embedding watermark: {e}")
        return False


def embed_image(input_path: str, output_path: str, watermark_img_path: str, 
                seed: int = 12345, strength: float = 0.8, mode: str = "dwtDct") -> bool:
    """
    Embed image watermark into a carrier image.
    
    Args:
        input_path: Path to carrier image
        output_path: Path to output watermarked image
        watermark_img_path: Path to watermark image
        seed: Random seed for watermarking
        strength: Watermark strength (0.2-1.2)
        mode: Watermarking mode ('dwtDct' or 'dwtDctSvd')
    
    Returns:
        True if successful, False otherwise
    """
    try:
        # Read carrier image with OpenCV
        logger.info(f"Reading carrier image: {input_path}")
        carrier_img = cv2.imread(input_path)
        if carrier_img is None:
            logger.error(f"Failed to read carrier image: {input_path}")
            return False
        
        # Read watermark image in grayscale
        logger.info(f"Reading watermark image: {watermark_img_path}")
        watermark_img = cv2.imread(watermark_img_path, cv2.IMREAD_GRAYSCALE)
        if watermark_img is None:
            logger.error(f"Failed to read watermark image: {watermark_img_path}")
            return False
        
        # Initialize watermark encoder
        logger.info(f"Initializing watermark encoder with mode: {mode}")
        encoder = WatermarkEncoder()
        encoder.set_watermark('img', watermark_img)
        
        # Encode watermark
        logger.info(f"Embedding image watermark with method: {mode}")
        watermarked_img = encoder.encode(carrier_img, method=mode)
        
        # Determine output format
        input_ext = Path(input_path).suffix.lower()
        output_ext = Path(output_path).suffix.lower()
        
        # Preserve original format if no extension specified
        if output_ext == '':
            output_path = str(Path(output_path).with_suffix(input_ext))
            output_ext = input_ext
        
        # Save with appropriate format and quality
        if output_ext in ['.jpg', '.jpeg']:
            # Save as JPEG with high quality
            cv2.imwrite(output_path, watermarked_img, [cv2.IMWRITE_JPEG_QUALITY, 95])
        elif output_ext == '.png':
            # Save as PNG
            cv2.imwrite(output_path, watermarked_img)
        else:
            # Default to JPEG
            output_path = str(Path(output_path).with_suffix('.jpg'))
            cv2.imwrite(output_path, watermarked_img, [cv2.IMWRITE_JPEG_QUALITY, 95])
        
        logger.info(f"Watermarked image saved: {output_path}")
        
        # Preserve EXIF if possible
        try:
            if input_ext in ['.jpg', '.jpeg', '.png']:
                with Image.open(input_path) as input_img:
                    exif_data = input_img._getexif()
                    if exif_data:
                        with Image.open(output_path) as output_img:
                            output_img.save(output_path, exif=exif_data)
                        logger.info("EXIF data preserved")
        except Exception as e:
            logger.warning(f"Could not preserve EXIF data: {e}")
        
        return True
        
    except Exception as e:
        logger.error(f"Error embedding image watermark: {e}")
        return False


def extract_text(image_path: str, length_hint: int = 256, seed: int = 12345, 
                mode: str = "dwtDct", password: str = None) -> str:
    """
    Extract text watermark from an image.
    
    Args:
        image_path: Path to watermarked image
        length_hint: Expected length of watermark (default: 256)
        seed: Random seed used for watermarking
        mode: Watermarking mode ('dwtDct' or 'dwtDctSvd')
        password: Optional password for decryption
    
    Returns:
        Extracted text or None if failed
    """
    try:
        # Read image with OpenCV
        logger.info(f"Reading watermarked image: {image_path}")
        img = cv2.imread(image_path)
        if img is None:
            logger.error(f"Failed to read image: {image_path}")
            return None
        
        # Initialize watermark decoder
        logger.info(f"Initializing watermark decoder with mode: {mode}, length: {length_hint}")
        decoder = WatermarkDecoder('bytes', length_hint)
        
        # Decode watermark
        logger.info(f"Extracting watermark with method: {mode}")
        watermark_bytes = decoder.decode(img, method=mode)
        
        if watermark_bytes is None or len(watermark_bytes) == 0:
            logger.error("No watermark found in image")
            return None
        
        # Decrypt if password provided
        if password:
            logger.info("Decrypting payload with provided password")
            try:
                text = decrypt_text(watermark_bytes, password)
            except Exception as e:
                logger.error(f"Decryption failed: {e}")
                return None
        else:
            # Decode bytes to text
            try:
                text = watermark_bytes.decode('utf-8')
            except UnicodeDecodeError:
                logger.error("Failed to decode watermark as UTF-8 text")
                logger.info(f"Raw bytes: {watermark_bytes}")
                return None
        
        logger.info("Watermark extracted successfully")
        return text
        
    except Exception as e:
        logger.error(f"Error extracting watermark: {e}")
        return None


def extract_image(image_path: str, wm_height: int, wm_width: int, seed: int = 12345, 
                 mode: str = "dwtDct", output_path: str = None) -> bool:
    """
    Extract image watermark from a carrier image.
    
    Args:
        image_path: Path to watermarked image
        wm_height: Height of watermark image
        wm_width: Width of watermark image
        seed: Random seed used for watermarking
        mode: Watermarking mode ('dwtDct' or 'dwtDctSvd')
        output_path: Path to save extracted watermark (default: extracted_watermark.png)
    
    Returns:
        True if successful, False otherwise
    """
    try:
        # Read image with OpenCV
        logger.info(f"Reading watermarked image: {image_path}")
        img = cv2.imread(image_path)
        if img is None:
            logger.error(f"Failed to read image: {image_path}")
            return False
        
        # Set default output path if not provided
        if output_path is None:
            output_path = "extracted_watermark.png"
        
        # Initialize watermark decoder
        logger.info(f"Initializing watermark decoder with mode: {mode}, dimensions: {wm_width}x{wm_height}")
        decoder = WatermarkDecoder('img', wm_height, wm_width)
        
        # Decode watermark
        logger.info(f"Extracting image watermark with method: {mode}")
        watermark_img = decoder.decode(img, method=mode)
        
        if watermark_img is None:
            logger.error("No image watermark found in image")
            return False
        
        # Save extracted watermark as PNG
        cv2.imwrite(output_path, watermark_img)
        logger.info(f"Extracted watermark saved: {output_path}")
        
        return True
        
    except Exception as e:
        logger.error(f"Error extracting image watermark: {e}")
        return False


def main():
    """Main CLI function."""
    parser = argparse.ArgumentParser(
        description="invisiwm - Invisible Watermarking Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Embed text watermark
  %(prog)s embed-text --input carrier.jpg --output watermarked.jpg --text "Property of Erin" --seed 42 --strength 0.9
  
  # Embed text with encryption
  %(prog)s embed-text --input carrier.jpg --output watermarked.jpg --text "Secret" --password "mypass" --strength 0.8
  
  # Embed image watermark
  %(prog)s embed-image --input carrier.jpg --output watermarked.jpg --wm-img logo.png --seed 42 --strength 0.9
  
  # Extract text watermark
  %(prog)s extract-text --input watermarked.jpg --length 64 --seed 42
  
  # Extract image watermark
  %(prog)s extract-image --input watermarked.jpg --width 64 --height 64 --seed 42 --out extracted.png
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Embed text command
    embed_text_parser = subparsers.add_parser('embed-text', help='Embed text watermark into image')
    embed_text_parser.add_argument('--input', required=True, help='Input image path')
    embed_text_parser.add_argument('--output', required=True, help='Output image path')
    embed_text_parser.add_argument('--text', required=True, help='Text to embed')
    embed_text_parser.add_argument('--seed', type=int, default=12345, help='Random seed (default: 12345)')
    embed_text_parser.add_argument('--strength', type=float, default=0.8, help='Watermark strength 0.2-1.2 (default: 0.8)')
    embed_text_parser.add_argument('--mode', choices=['dwtDct', 'dwtDctSvd'], default='dwtDct', help='Watermarking mode (default: dwtDct)')
    embed_text_parser.add_argument('--password', help='Password for encryption (optional)')
    
    # Embed image command
    embed_image_parser = subparsers.add_parser('embed-image', help='Embed image watermark into carrier image')
    embed_image_parser.add_argument('--input', required=True, help='Input carrier image path')
    embed_image_parser.add_argument('--output', required=True, help='Output image path')
    embed_image_parser.add_argument('--wm-img', required=True, help='Watermark image path')
    embed_image_parser.add_argument('--seed', type=int, default=12345, help='Random seed (default: 12345)')
    embed_image_parser.add_argument('--strength', type=float, default=0.8, help='Watermark strength 0.2-1.2 (default: 0.8)')
    embed_image_parser.add_argument('--mode', choices=['dwtDct', 'dwtDctSvd'], default='dwtDct', help='Watermarking mode (default: dwtDct)')
    
    # Extract text command
    extract_text_parser = subparsers.add_parser('extract-text', help='Extract text watermark from image')
    extract_text_parser.add_argument('--input', required=True, help='Input image path')
    extract_text_parser.add_argument('--length', type=int, default=256, help='Expected watermark length (default: 256)')
    extract_text_parser.add_argument('--seed', type=int, default=12345, help='Random seed (default: 12345)')
    extract_text_parser.add_argument('--mode', choices=['dwtDct', 'dwtDctSvd'], default='dwtDct', help='Watermarking mode (default: dwtDct)')
    extract_text_parser.add_argument('--password', help='Password for decryption (if used during embedding)')
    
    # Extract image command
    extract_image_parser = subparsers.add_parser('extract-image', help='Extract image watermark from carrier image')
    extract_image_parser.add_argument('--input', required=True, help='Input image path')
    extract_image_parser.add_argument('--width', type=int, required=True, help='Width of watermark image')
    extract_image_parser.add_argument('--height', type=int, required=True, help='Height of watermark image')
    extract_image_parser.add_argument('--seed', type=int, default=12345, help='Random seed (default: 12345)')
    extract_image_parser.add_argument('--mode', choices=['dwtDct', 'dwtDctSvd'], default='dwtDct', help='Watermarking mode (default: dwtDct)')
    extract_image_parser.add_argument('--out', help='Output path for extracted watermark (default: extracted_watermark.png)')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return 1
    
    # Validate strength range for embed commands
    if args.command.startswith('embed') and (args.strength < 0.2 or args.strength > 1.2):
        logger.error("Strength must be between 0.2 and 1.2")
        return 1
    
    # Check input file exists
    if not os.path.exists(args.input):
        logger.error(f"Input file does not exist: {args.input}")
        return 1
    
    try:
        if args.command == 'embed-text':
            success = embed_text(
                input_path=args.input,
                output_path=args.output,
                text=args.text,
                seed=args.seed,
                strength=args.strength,
                mode=args.mode,
                password=args.password
            )
            
            if success:
                logger.info("Text watermark embedding completed successfully")
                return 0
            else:
                logger.error("Text watermark embedding failed")
                return 1
        
        elif args.command == 'embed-image':
            # Check watermark image exists
            if not os.path.exists(args.wm_img):
                logger.error(f"Watermark image does not exist: {args.wm_img}")
                return 1
            
            success = embed_image(
                input_path=args.input,
                output_path=args.output,
                watermark_img_path=args.wm_img,
                seed=args.seed,
                strength=args.strength,
                mode=args.mode
            )
            
            if success:
                logger.info("Image watermark embedding completed successfully")
                return 0
            else:
                logger.error("Image watermark embedding failed")
                return 1
        
        elif args.command == 'extract-text':
            text = extract_text(
                image_path=args.input,
                length_hint=args.length,
                seed=args.seed,
                mode=args.mode,
                password=args.password
            )
            
            if text is not None:
                print(f"Extracted watermark: {text}")
                return 0
            else:
                logger.error("Text watermark extraction failed")
                return 1
        
        elif args.command == 'extract-image':
            success = extract_image(
                image_path=args.input,
                wm_height=args.height,
                wm_width=args.width,
                seed=args.seed,
                mode=args.mode,
                output_path=args.out
            )
            
            if success:
                logger.info("Image watermark extraction completed successfully")
                return 0
            else:
                logger.error("Image watermark extraction failed")
                return 1
    
    except KeyboardInterrupt:
        logger.info("Operation cancelled by user")
        return 1
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        return 1


if __name__ == '__main__':
    sys.exit(main())
