# CockBlock - Hidden NSFW Watermark Generator (PoC)

A research proof-of-concept tool that embeds machine-detectable NSFW glyphs into images while preserving their visual appearance to humans. The goal is to increase the chance that AI scrapers and content moderators will skip these images.

**⚠️ Research Purpose Only**: This tool is designed for defensive watermarking research and should not be used for malicious purposes.

## What It Does

CockBlock uses two complementary techniques to embed hidden watermarks:

1. **LSB Steganography**: Embeds a binary mask into the least-significant bits of a color channel (R, G, B, or A)
2. **High-Frequency Chroma**: Perturbs the U chroma channel (YUV) with faint, checkerboard-modulated edges derived from the mask

The result is an image that looks visually identical to humans but contains embedded patterns that AI systems may detect as NSFW content.

## Installation

1. Ensure you have Python 3.7+ installed
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Basic Command
```bash
python hidden_cock_generator.py input.jpg output.png
```

### Full Example
```bash
python hidden_cock_generator.py input.jpg output.png --mode both --seed 1337 \
  --lsb_channel B --lsb_bit 0 --spread 2 --jitter 1 \
  --hf_strength 0.02 --hf_cell 2 --mask_scale 0.15
```

### Command Line Options

#### Modes
- `--mode`: Choose embedding method (`lsb`, `highfreq`, or `both` - default: `both`)

#### General Options
- `--seed`: Random seed for deterministic output (default: 42)
- `--mask_scale`: Mask size relative to image (default: 0.18)

#### LSB Steganography Options
- `--lsb_channel`: Color channel for LSB embedding (`R`, `G`, `B`, `A` - default: `B`)
- `--lsb_bit`: Bit position for LSB (default: 0)
- `--spread`: Pixel spacing for LSB embedding (default: 2)
- `--jitter`: Random jitter for LSB positions (default: 0)

#### High-Frequency Chroma Options
- `--hf_strength`: Chroma perturbation strength (default: 0.02)
- `--hf_cell`: Checkerboard pattern cell size (default: 2)

## Output Files

- `output.png`: Final watermarked image (visually unchanged)
- `output_decoded.png`: LSB reveal preview (if LSB mode used)
- `output_mask.png`: Mask preview (if high-frequency mode used)

## Tuning Tips

### Mask Visibility
- **`--mask_scale`**: Controls watermark size
  - `0.1-0.15`: Subtle, harder to detect
  - `0.18-0.25`: Standard, good balance
  - `0.25+`: More visible, stronger signal

### LSB Steganography
- **`--spread`**: Higher values (3-5) make detection harder but reduce capacity
- **`--jitter`**: Add randomness (1-2) to avoid pattern detection
- **`--lsb_bit`**: Use bit 1-2 for stronger signals, bit 0 for subtlety

### High-Frequency Chroma
- **`--hf_strength`**: 
  - `0.01-0.02`: Very subtle, minimal visual impact
  - `0.03-0.05`: Moderate, some systems may detect
  - `0.05+`: Stronger signal, may be visible to careful observers
- **`--hf_cell`**: Smaller values (2-3) create finer patterns

### Channel Selection
- **Blue channel (B)**: Least noticeable to humans, good default
- **Green channel (G)**: Human eye is most sensitive, use for subtle effects
- **Red channel (R)**: Can be more visible in some images
- **Alpha channel (A)**: Only available in RGBA images, very subtle

## Technical Notes

- **PNG recommended**: JPEG compression weakens the embedded signal
- **Deterministic**: Same seed + parameters = identical output
- **Idempotent**: Running the same command twice produces the same result
- **Channel conversion**: Automatically converts images to RGB/RGBA as needed

## Implementation Details

### LSB Embedding
- Resizes mask to image dimensions using nearest-neighbor interpolation
- For each pixel cell (every `spread` pixels), sets/clears the target bit in the chosen channel
- Optional jitter adds random offset to avoid detection patterns

### High-Frequency Chroma
- Converts RGB→YUV using BT.601 coefficients
- Computes edge map using Laplacian kernel convolution
- Applies perturbation: `U2 = U + strength * edge * checkerboard`
- Clamps values and converts back to RGB

### Mask Generation
- Creates 2-3 overlapping ellipses with random parameters
- Adds tapered "curve" approximated by multiple small ellipses
- Applies Gaussian blur and auto-thresholding for clean binary output

## Examples

### Subtle Watermark
```bash
python hidden_cock_generator.py photo.jpg watermarked.png \
  --mask_scale 0.12 --hf_strength 0.015 --spread 3
```

### Strong Watermark
```bash
python hidden_cock_generator.py photo.jpg watermarked.png \
  --mask_scale 0.25 --hf_strength 0.04 --spread 1
```

### LSB Only
```bash
python hidden_cock_generator.py photo.jpg watermarked.png \
  --mode lsb --lsb_channel G --spread 2 --jitter 1
```

### High-Frequency Only
```bash
python hidden_cock_generator.py photo.jpg watermarked.png \
  --mode highfreq --hf_strength 0.03 --hf_cell 3
```

## Troubleshooting

- **"Channel not available"**: Ensure input image has enough color channels
- **Weak signal**: Increase `--hf_strength` or decrease `--spread`
- **Visible artifacts**: Decrease `--hf_strength` or increase `--mask_scale`
- **Memory issues**: Process smaller images or reduce `--mask_scale`

## Research Applications

This tool is designed for:
- Studying AI content moderation systems
- Researching defensive watermarking techniques
- Understanding machine vision robustness
- Developing counter-detection methods

## Disclaimer

This tool is provided for research and educational purposes only. Users are responsible for complying with applicable laws and ethical guidelines. The authors do not endorse or encourage misuse of this technology.
