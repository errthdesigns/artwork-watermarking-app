#!/usr/bin/env python3
"""
Batch processing script for CockBlock tool.
Processes all images in ./in/ folder and saves results to ./out/ folder.
"""

import os
import subprocess
import sys
from pathlib import Path

def get_image_files(input_dir):
    """Get all image files from input directory."""
    image_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.tif', '.webp'}
    image_files = []
    
    for file_path in Path(input_dir).iterdir():
        if file_path.is_file() and file_path.suffix.lower() in image_extensions:
            image_files.append(file_path)
    
    return sorted(image_files)

def process_batch(input_dir="./in", output_dir="./out", **kwargs):
    """Process all images in input directory."""
    
    # Create output directory if it doesn't exist
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    
    # Get all image files
    image_files = get_image_files(input_dir)
    
    if not image_files:
        print(f"No image files found in {input_dir}")
        return
    
    print(f"Found {len(image_files)} images to process")
    
    # Build command arguments
    cmd_args = ["python", "hidden_cock_generator.py"]
    
    # Add optional parameters
    for key, value in kwargs.items():
        if value is not None:
            cmd_args.extend([f"--{key}", str(value)])
    
    # Process each image
    for i, input_file in enumerate(image_files, 1):
        print(f"\nProcessing {i}/{len(image_files)}: {input_file.name}")
        
        # Generate output filename
        output_file = Path(output_dir) / f"{input_file.stem}_watermarked.png"
        
        # Build full command
        full_cmd = cmd_args + [str(input_file), str(output_file)]
        
        try:
            # Run the command
            result = subprocess.run(full_cmd, capture_output=True, text=True, check=True)
            print(f"✓ Success: {output_file.name}")
            
            # Show any output
            if result.stdout.strip():
                print(f"  Output: {result.stdout.strip()}")
                
        except subprocess.CalledProcessError as e:
            print(f"✗ Error processing {input_file.name}: {e}")
            if e.stderr.strip():
                print(f"  Error: {e.stderr.strip()}")
        except Exception as e:
            print(f"✗ Unexpected error processing {input_file.name}: {e}")
    
    print(f"\nBatch processing complete! Check {output_dir} for results.")

def main():
    """Main function with command line interface."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Batch process images with CockBlock watermarking",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s                                    # Use default settings
  %(prog)s --seed 1337                       # Set specific seed
  %(prog)s --mode lsb --lsb_channel G        # LSB only in green channel
  %(prog)s --hf_strength 0.03 --mask_scale 0.2  # Stronger watermark
        """
    )
    
    # Directory options
    parser.add_argument('--input', default='./in',
                       help='Input directory (default: ./in)')
    parser.add_argument('--output', default='./out',
                       help='Output directory (default: ./out)')
    
    # Watermarking options (same as main tool)
    parser.add_argument('--mode', choices=['lsb', 'highfreq', 'both'],
                       default='both', help='Embedding mode (default: both)')
    parser.add_argument('--seed', type=int, default=42,
                       help='Random seed (default: 42)')
    parser.add_argument('--mask_scale', type=float, default=0.18,
                       help='Mask scale (default: 0.18)')
    
    # LSB options
    parser.add_argument('--lsb_channel', choices=['R', 'G', 'B', 'A'], default='B',
                       help='LSB channel (default: B)')
    parser.add_argument('--lsb_bit', type=int, default=0,
                       help='LSB bit position (default: 0)')
    parser.add_argument('--spread', type=int, default=2,
                       help='LSB spread (default: 2)')
    parser.add_argument('--jitter', type=int, default=0,
                       help='LSB jitter (default: 0)')
    
    # High-frequency options
    parser.add_argument('--hf_strength', type=float, default=0.02,
                       help='High-frequency strength (default: 0.02)')
    parser.add_argument('--hf_cell', type=int, default=2,
                       help='High-frequency cell size (default: 2)')
    
    args = parser.parse_args()
    
    # Check if input directory exists
    if not Path(args.input).exists():
        print(f"Error: Input directory '{args.input}' does not exist")
        print("Create the directory and add some images, or use --input to specify a different path")
        sys.exit(1)
    
    # Check if main tool exists
    if not Path("hidden_cock_generator.py").exists():
        print("Error: hidden_cock_generator.py not found in current directory")
        print("Make sure you're running this script from the same directory as the main tool")
        sys.exit(1)
    
    # Convert args to kwargs for processing
    kwargs = {
        'mode': args.mode,
        'seed': args.seed,
        'mask_scale': args.mask_scale,
        'lsb_channel': args.lsb_channel,
        'lsb_bit': args.lsb_bit,
        'spread': args.spread,
        'jitter': args.jitter,
        'hf_strength': args.hf_strength,
        'hf_cell': args.hf_cell,
    }
    
    # Process the batch
    process_batch(args.input, args.output, **kwargs)

if __name__ == '__main__':
    main()
