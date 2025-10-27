import os
import time
from PIL import Image, ImageDraw

INPUT_DIR = "input_images"
OUTPUT_DIR = "output_seq"
WATERMARK_TEXT = "ZAWAR"
SIZE = (128, 128)

def add_watermark(image):
    draw = ImageDraw.Draw(image)
    draw.text((10, 10), WATERMARK_TEXT, fill="white")
    return image

def process_image(input_path, output_path):
    img = Image.open(input_path).convert("RGB")
    img = img.resize(SIZE)
    img = add_watermark(img)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    img.save(output_path)

def main():
    start = time.perf_counter()

    for root, _, files in os.walk(INPUT_DIR):
        for file in files:
            if file.lower().endswith((".jpg", ".jpeg", ".png")):
                input_path = os.path.join(root, file)
                rel_path = os.path.relpath(root, INPUT_DIR)
                output_path = os.path.join(OUTPUT_DIR, rel_path, file)
                process_image(input_path, output_path)

    end = time.perf_counter()
    print(f"Sequential Processing Time: {end - start:.2f} seconds")

if __name__ == "__main__":
    main()

