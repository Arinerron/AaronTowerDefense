#!/usr/bin/env python3
"""
Script to create weapon6.png and weapon6a.png from a source image.
Maintains the same dimensions and format as the original files.
"""

from PIL import Image
import sys
import os

def create_weapon_images(input_path, output_dir):
    """
    Create weapon6.png and weapon6a.png from an input image.

    Args:
        input_path: Path to the source image
        output_dir: Directory to save the output images
    """
    # Load the input image
    try:
        source_img = Image.open(input_path)
        print(f"Loaded source image: {input_path}")
        print(f"Source dimensions: {source_img.size}")
    except Exception as e:
        print(f"Error loading image: {e}")
        sys.exit(1)

    # Create weapon6a.png (32x32 single tile)
    weapon6a = source_img.resize((32, 32), Image.Resampling.LANCZOS)
    weapon6a_path = os.path.join(output_dir, "weapon6a.png")
    weapon6a.save(weapon6a_path, "PNG")
    print(f"Created weapon6a.png: 32x32")

    # Create weapon6.png (512x128 - a 16x4 grid of 32x32 tiles)
    # This is 16 columns and 4 rows of the same 32x32 tile
    weapon6 = Image.new("RGBA", (512, 128))

    # Paste the 32x32 tile 64 times (16 columns × 4 rows)
    for row in range(4):
        for col in range(16):
            x = col * 32
            y = row * 32
            weapon6.paste(weapon6a, (x, y))

    weapon6_path = os.path.join(output_dir, "weapon6.png")
    weapon6.save(weapon6_path, "PNG")
    print(f"Created weapon6.png: 512x128 (16x4 grid of 32x32 tiles)")

    print(f"\nOutput files saved to: {output_dir}")
    print(f"  - {weapon6a_path}")
    print(f"  - {weapon6_path}")

def main():
    # Default parameters
    input_image = os.path.expanduser("~/Downloads/pippin2.png")
    output_directory = os.path.expanduser("~")

    # Allow command line override
    if len(sys.argv) > 1:
        input_image = sys.argv[1]
    if len(sys.argv) > 2:
        output_directory = sys.argv[2]

    # Verify input file exists
    if not os.path.exists(input_image):
        print(f"Error: Input file not found: {input_image}")
        sys.exit(1)

    # Create output directory if it doesn't exist
    os.makedirs(output_directory, exist_ok=True)

    print(f"Input image: {input_image}")
    print(f"Output directory: {output_directory}")
    print("-" * 50)

    create_weapon_images(input_image, output_directory)

if __name__ == "__main__":
    main()
