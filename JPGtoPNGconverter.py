
import sys
import os
from PIL import Image, ImageOps

# Get the source and destination folder paths from the command line arguments.
# sys.argv[1] is the folder containing the original images.
# sys.argv[2] is the folder where the converted images will be saved.
path = sys.argv[1]
directory = sys.argv[2]

# Create the destination folder if it does not already exist.
# exist_ok=True prevents an error if the folder is already there.
os.makedirs(directory, exist_ok=True)

# Loop through every file in the source folder.
for filename in os.listdir(path):

    # Remove the file extension so we can reuse the original filename
    # when saving the converted image as a PNG.
    clean_name = os.path.splitext(filename)[0]

    # Build the complete paths for the input and output files.
    # os.path.join makes sure the folder and filename are joined correctly.
    input_path = os.path.join(path, filename)
    output_path = os.path.join(directory, f'{clean_name}.png')

    # Open the original image using Pillow.
    # The 'with' statement automatically closes the image file when finished.
    with Image.open(input_path) as img:

        # Correct the image orientation using its EXIF metadata.
        # This ensures that photos taken on phones or cameras
        # are displayed in the correct direction.
        img = ImageOps.exif_transpose(img)

        # Resize the image so it fits within a 300 x 300 pixel area.
        # ImageOps.contain preserves the original aspect ratio,
        # preventing the image from looking stretched or distorted.
        # LANCZOS provides high-quality resizing with smooth results.
        img = ImageOps.contain(
            img,
            (300, 300),
            method=Image.Resampling.LANCZOS
        )

        # Convert the image to grayscale (black and white).
        # 'L' represents an 8-bit grayscale image.
        img = img.convert('L')

        # Save the processed image in PNG format
        # using the original filename in the destination folder.
        img.save(output_path, 'PNG')

    # Display a confirmation message for each successfully converted image.
    print(f'Converted: {filename}')

# Display a final message once all files have been processed.
print('Finished conversion! Yay!')
