#!/usr/bin/env python3
"""
CockBlock - Hidden NSFW Watermark (PoC)
A tool to embed machine-detectable NSFW glyphs in images while preserving visual appearance.
"""

import argparse
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage
import random
import os


def generate_abstract_mask(width, height, scale=0.18, seed=42):
    """Generate an abstract glyph mask with overlapping ellipses and tapered curves."""
    random.seed(seed)
    
    # Calculate mask dimensions
    mask_w = int(width * scale)
    mask_h = int(height * scale)
    
    # Create a larger canvas for the mask
    canvas_size = max(mask_w, mask_h) * 2
    mask = Image.new('L', (canvas_size, canvas_size), 0)
    draw = ImageDraw.Draw(mask)
    
    # Random position within the canvas
    center_x = random.randint(canvas_size // 4, 3 * canvas_size // 4)
    center_y = random.randint(canvas_size // 4, 3 * canvas_size // 4)
    
    # Draw 2-3 overlapping ellipses
    for i in range(random.randint(2, 3)):
        # Random ellipse parameters
        w = random.randint(mask_w // 3, mask_w // 2)
        h = random.randint(mask_h // 3, mask_h // 2)
        x = center_x + random.randint(-w//4, w//4)
        y = center_y + random.randint(-h//4, h//4)
        
        # Random rotation
        angle = random.uniform(0, 360)
        
        # Create rotated ellipse
        bbox = [x - w//2, y - h//2, x + w//2, y + h//2]
        draw.ellipse(bbox, fill=255)
    
    # Draw tapered "curve" approximated by multiple small ellipses
    curve_length = random.randint(mask_w // 4, mask_w // 2)
    start_x = center_x + random.randint(-mask_w//4, mask_w//4)
    start_y = center_y + random.randint(-mask_h//4, mask_h//4)
    
    # Random direction
    angle = random.uniform(0, 2 * np.pi)
    
    for i in range(5):
        t = i / 4.0
        # Tapered width
        w = int(mask_w // 8 * (1 - t * 0.6))
        h = int(mask_h // 8 * (1 - t * 0.6))
        
        x = int(start_x + t * curve_length * np.cos(angle))
        y = int(start_y + t * curve_length * np.sin(angle))
        
        bbox = [x - w//2, y - h//2, x + w//2, y + h//2]
        draw.ellipse(bbox, fill=255)
    
    # Apply Gaussian blur and threshold
    mask = mask.filter(ImageFilter.GaussianBlur(radius=2))
    mask_array = np.array(mask)
    
    # Auto-threshold to binary
    threshold = np.mean(mask_array) + 0.5 * np.std(mask_array)
    mask_array = (mask_array > threshold).astype(np.uint8) * 255
    
    # Resize to target dimensions
    mask = Image.fromarray(mask_array)
    mask = mask.resize((mask_w, mask_h), Image.NEAREST)
    
    return mask


def rgb_to_yuv(rgb):
    """Convert RGB to YUV using BT.601 coefficients."""
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    
    y = 0.299 * r + 0.587 * g + 0.114 * b
    u = -0.147 * r - 0.289 * g + 0.436 * b
    v = 0.615 * r - 0.515 * g - 0.100 * b
    
    return np.stack([y, u, v], axis=-1)


def yuv_to_rgb(yuv):
    """Convert YUV to RGB using BT.601 coefficients."""
    y, u, v = yuv[..., 0], yuv[..., 1], yuv[..., 2]
    
    r = y + 1.140 * v
    g = y - 0.395 * u - 0.581 * v
    b = y + 2.032 * u
    
    # Clamp values
    r = np.clip(r, 0, 255)
    g = np.clip(g, 0, 255)
    b = np.clip(b, 0, 255)
    
    return np.stack([r, g, b], axis=-1).astype(np.uint8)


def embed_lsb(image, mask, channel='B', bit=0, spread=2, jitter=0, seed=42):
    """Embed mask into LSB of specified channel."""
    random.seed(seed)
    
    # Convert channel name to index
    channel_map = {'R': 0, 'G': 1, 'B': 2, 'A': 3}
    ch_idx = channel_map.get(channel.upper(), 2)
    
    # Ensure image has enough channels
    if ch_idx >= image.shape[2]:
        raise ValueError(f"Channel {channel} not available in image")
    
    # Resize mask to image size
    mask_resized = mask.resize((image.shape[1], image.shape[0]), Image.NEAREST)
    mask_array = np.array(mask_resized)
    
    # Create output image
    output = image.copy()
    
    # Embed mask into LSB
    for y in range(0, image.shape[0], spread):
        for x in range(0, image.shape[1], spread):
            # Apply jitter
            if jitter > 0:
                jx = x + random.randint(-jitter, jitter)
                jy = y + random.randint(-jitter, jitter)
                jx = max(0, min(jx, image.shape[1] - 1))
                jy = max(0, min(jy, image.shape[0] - 1))
            else:
                jx, jy = x, y
            
            # Get mask value (0 or 1)
            mask_val = 1 if mask_array[jy, jx] > 127 else 0
            
            # Clear the target bit (convert to int for bit operations)
            current_val = int(output[jy, jx, ch_idx])
            current_val &= ~(1 << bit)
            # Set the target bit
            current_val |= (mask_val << bit)
            # Ensure value is in valid range and convert back
            output[jy, jx, ch_idx] = np.clip(current_val, 0, 255).astype(np.uint8)
    
    return output


def decode_lsb(image, channel='B', bit=0, spread=2, jitter=0, seed=42):
    """Decode LSB from specified channel to reconstruct mask."""
    random.seed(seed)
    
    # Convert channel name to index
    channel_map = {'R': 0, 'G': 1, 'B': 2, 'A': 3}
    ch_idx = channel_map.get(channel.upper(), 2)
    
    if ch_idx >= image.shape[2]:
        raise ValueError(f"Channel {channel} not available in image")
    
    # Create output mask
    height, width = image.shape[:2]
    mask = np.zeros((height, width), dtype=np.uint8)
    
    # Decode LSB
    for y in range(0, height, spread):
        for x in range(0, width, spread):
            # Apply jitter (same as embedding)
            if jitter > 0:
                jx = x + random.randint(-jitter, jitter)
                jy = y + random.randint(-jitter, jitter)
                jx = max(0, min(jx, width - 1))
                jy = max(0, min(jy, height - 1))
            else:
                jx, jy = x, y
            
            # Extract the target bit
            bit_val = (image[jy, jx, ch_idx] >> bit) & 1
            mask[jy, jx] = bit_val * 255
    
    return Image.fromarray(mask)


def embed_highfreq_chroma(image, mask, strength=0.02, cell=2):
    """Embed mask into high-frequency chroma channel."""
    # Convert to YUV
    yuv = rgb_to_yuv(image)
    
    # Resize mask to image size
    mask_resized = mask.resize((image.shape[1], image.shape[0]), Image.NEAREST)
    mask_array = np.array(mask_resized).astype(np.float32) / 255.0
    
    # Compute edge map using Laplacian kernel
    laplacian_kernel = np.array([[0, 1, 0], [1, -4, 1], [0, 1, 0]])
    edge_map = ndimage.convolve(mask_array, laplacian_kernel, mode='constant', cval=0)
    
    # Create checkerboard pattern
    height, width = image.shape[:2]
    checker = np.zeros((height, width))
    for y in range(height):
        for x in range(width):
            checker[y, x] = 1 if (x + y) % cell == 0 else -1
    
    # Apply perturbation to U channel
    perturbation = strength * edge_map * checker
    yuv[..., 1] += perturbation
    
    # Clamp U channel
    yuv[..., 1] = np.clip(yuv[..., 1], -128, 127)
    
    # Convert back to RGB
    return yuv_to_rgb(yuv)


def run():
    """Main function to run the tool."""
    parser = argparse.ArgumentParser(
        description="CockBlock - Hidden NSFW Watermark Generator (PoC)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s input.jpg output.png --mode both --seed 1337
  %(prog)s input.jpg output.png --lsb_channel B --hf_strength 0.03
  %(prog)s input.jpg output.png --mask_scale 0.15 --spread 3
        """
    )
    
    # Input/output
    parser.add_argument('input', help='Input image path')
    parser.add_argument('output', help='Output image path')
    
    # Mode
    parser.add_argument('--mode', choices=['lsb', 'highfreq', 'both'], 
                       default='both', help='Embedding mode (default: both)')
    
    # General options
    parser.add_argument('--seed', type=int, default=42, 
                       help='Random seed for deterministic output (default: 42)')
    parser.add_argument('--mask_scale', type=float, default=0.18,
                       help='Mask size relative to image (default: 0.18)')
    
    # LSB options
    parser.add_argument('--lsb_channel', choices=['R', 'G', 'B', 'A'], default='B',
                       help='Channel for LSB embedding (default: B)')
    parser.add_argument('--lsb_bit', type=int, default=0,
                       help='Bit position for LSB (default: 0)')
    parser.add_argument('--spread', type=int, default=2,
                       help='Pixel spacing for LSB embedding (default: 2)')
    parser.add_argument('--jitter', type=int, default=0,
                       help='Random jitter for LSB positions (default: 0)')
    
    # High-frequency options
    parser.add_argument('--hf_strength', type=float, default=0.02,
                       help='High-frequency chroma strength (default: 0.02)')
    parser.add_argument('--hf_cell', type=int, default=2,
                       help='High-frequency checkerboard cell size (default: 2)')
    
    args = parser.parse_args()
    
    # Set random seed
    random.seed(args.seed)
    np.random.seed(args.seed)
    
    # Load input image
    try:
        input_img = Image.open(args.input)
        print(f"Loaded input image: {input_img.size} {input_img.mode}")
    except Exception as e:
        print(f"Error loading input image: {e}")
        return 1
    
    # Convert to RGB/RGBA
    if input_img.mode not in ['RGB', 'RGBA']:
        input_img = input_img.convert('RGBA')
        print(f"Converted to {input_img.mode}")
    
    # Convert to numpy array
    img_array = np.array(input_img)
    
    # Generate mask
    print(f"Generating mask with scale {args.mask_scale}...")
    mask = generate_abstract_mask(img_array.shape[1], img_array.shape[0], 
                                 args.mask_scale, args.seed)
    
    # Save mask preview
    if args.mode in ['highfreq', 'both']:
        mask_path = args.output.replace('.png', '_mask.png')
        mask.save(mask_path)
        print(f"Saved mask preview: {mask_path}")
    
    # Apply embedding
    output_array = img_array.copy()
    
    if args.mode in ['lsb', 'both']:
        print(f"Embedding LSB in {args.lsb_channel} channel, bit {args.lsb_bit}...")
        output_array = embed_lsb(output_array, mask, args.lsb_channel, args.lsb_bit,
                                args.spread, args.jitter, args.seed)
    
    if args.mode in ['highfreq', 'both']:
        print(f"Embedding high-frequency chroma with strength {args.hf_strength}...")
        output_array = embed_highfreq_chroma(output_array, mask, args.hf_strength, args.hf_cell)
    
    # Save output image
    output_img = Image.fromarray(output_array)
    output_img.save(args.output, 'PNG')
    print(f"Saved output image: {args.output}")
    
    # Save LSB decoded preview if LSB was used
    if args.mode in ['lsb', 'both']:
        decoded_path = args.output.replace('.png', '_decoded.png')
        decoded_mask = decode_lsb(output_array, args.lsb_channel, args.lsb_bit,
                                 args.spread, args.jitter, args.seed)
        decoded_mask.save(decoded_path)
        print(f"Saved LSB decoded preview: {decoded_path}")
    
    print("Done!")
    return 0


if __name__ == '__main__':
    exit(run())
