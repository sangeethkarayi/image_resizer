import os
from PIL import Image

# Input and output folders
input_folder = "input_images"
output_folder = "output_images"

# Resize settings
new_width = 800
new_height = 600

# Create output folder if it doesn't exist
os.makedirs(output_folder, exist_ok=True)

# Process each image in the input folder
for filename in os.listdir(input_folder):
    if filename.lower().endswith((".png", ".jpg", ".jpeg", ".webp")):
        input_path = os.path.join(input_folder, filename)
        output_path = os.path.join(output_folder, filename)

        try:
            with Image.open(input_path) as img:
                resized_img = img.resize((new_width, new_height))
                resized_img.save(output_path)
                print(f"✅ Resized and saved: {output_path}")
        except Exception as e:
            print(f" Error processing {filename}: {e}")

print(" All images resized successfully!")
