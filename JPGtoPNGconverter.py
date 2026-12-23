import sys
import os
from PIL import Image, ImageOps

path = sys.argv[1]
directory = sys.argv[2]

# Create destination folder if it doesn't exist
os.makedirs(directory, exist_ok=True)

# Loop through all files in the source folder
for filename in os.listdir(path):

    # Get the filename without its extension
    clean_name = os.path.splitext(filename)[0]

    # Build the full file paths
    input_path = os.path.join(path, filename)
    output_path = os.path.join(directory, f'{clean_name}.png')

    # Open and convert the image
    with Image.open(input_path) as img:
        img.save(output_path, 'PNG')

        # Correct image orientation
        img = ImageOps.exif_transpose(img)

        # Resize to 300 x 300
        img = ImageOps.contain(
            img,
            (300, 300),
            method=Image.Resampling.LANCZOS
        )

        # Convert to black and white
        img = img.convert('L')

        # Save as PNG
        img.save(output_path, 'PNG')

    print(f'Converted: {filename}')

print('Finished conversion! Yay!')