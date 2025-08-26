from PIL import Image
import os

def convert_images(input_folder, output_format="png"):
    for file in os.listdir(input_folder):
        if file.endswith((".jpg", ".jpeg", ".png")):
            img = Image.open(os.path.join(input_folder, file))
            filename, _ = os.path.splitext(file)
            img.save(os.path.join(input_folder, f"{filename}.{output_format}"))
    print(f"✅ Converted all images to {output_format}!")

if __name__ == "__main__":
    folder = input("Enter image folder path: ")
    fmt = input("Enter output format (png/jpg): ")
    convert_images(folder, fmt)
