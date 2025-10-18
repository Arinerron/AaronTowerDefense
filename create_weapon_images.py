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

    The weapon6.png format is a 512x128 sprite sheet (16x4 grid of 32x32 tiles):
    - 16 columns: different rotation angles (evenly spaced at 22.5° apart)
    - 4 rows: animation states (idle, prepare fire, fire 1, fire 2)

    Rotation mapping (input image should face DOWN):
    - Column 0: 270° (down)
    - Column 4: 0° (right)
    - Column 8: 90° (up)
    - Column 12: 180° (left)

    Args:
        input_path: Path to the source image (should be facing DOWN)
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

    # Create base 32x32 tile from source (facing down)
    base_tile = source_img.resize((32, 32), Image.Resampling.LANCZOS)

    # Create weapon6a.png (32x32 single tile - frame 0, facing down)
    weapon6a_path = os.path.join(output_dir, "weapon6a.png")
    base_tile.save(weapon6a_path, "PNG")
    print(f"Created weapon6a.png: 32x32 (facing down)")

    # Create 16 rotated versions for each angle
    # Each frame is rotated 22.5° more than the previous
    print("\nGenerating 16 rotation angles:")
    rotated_tiles = []
    for frame in range(16):
        # Calculate rotation angle for this frame
        # Frame 0 faces down (270°), each subsequent frame rotates 22.5° counter-clockwise
        rotation_angle = (frame * 22.5) % 360

        # Rotate the tile (PIL rotates counter-clockwise for positive angles)
        # Use expand=False to keep the 32x32 size
        rotated = base_tile.rotate(rotation_angle, resample=Image.Resampling.BICUBIC, expand=False)
        rotated_tiles.append(rotated)

        # Calculate the actual facing direction
        facing_angle = (270 + rotation_angle) % 360
        print(f"  Frame {frame:2d}: rotate {rotation_angle:6.1f}° -> facing {facing_angle:6.1f}°")

    # Create weapon6.png (512x128 - a 16x4 grid of 32x32 tiles)
    # Each column is a different angle, each row is a different animation state
    weapon6 = Image.new("RGBA", (512, 128))

    print("\nBuilding sprite sheet (16 angles × 4 animation states)...")
    for row in range(4):
        animation_state = ["idle", "prepare fire", "fire 1", "fire 2"][row]
        for col in range(16):
            x = col * 32
            y = row * 32
            # For now, use the same rotated tile for all animation states
            # You can customize this later to have different images for each state
            weapon6.paste(rotated_tiles[col], (x, y))
        print(f"  Row {row}: {animation_state}")

    weapon6_path = os.path.join(output_dir, "weapon6.png")
    weapon6.save(weapon6_path, "PNG")
    print(f"\nCreated weapon6.png: 512x128 (16x4 grid of 32x32 tiles)")

    print(f"\nOutput files saved to: {output_dir}")
    print(f"  - {weapon6a_path}")
    print(f"  - {weapon6_path}")

def main():
    # Default parameters
    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_image = os.path.join(script_dir, "pippin2.png")
    output_directory = script_dir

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
