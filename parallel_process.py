import os
import time
import multiprocessing as mp
from PIL import Image, ImageDraw

# ---------- CONFIG ----------
INPUT_DIR = "input_images"
OUTPUT_DIR = "output_parallel"
WATERMARK_TEXT = "ZAWAR"
SIZE = (128, 128)

# ---------- FUNCTION: Add watermark ----------
def add_watermark(image):
    draw = ImageDraw.Draw(image)
    draw.text((10, 10), WATERMARK_TEXT, fill="white")
    return image

# ---------- FUNCTION: Process one image ----------
def process_image(args):
    input_path, output_path = args
    try:
        img = Image.open(input_path).convert("RGB")
        img = img.resize(SIZE)
        img = add_watermark(img)
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        img.save(output_path)
    except Exception as e:
        print(f"Error processing {input_path}: {e}")

# ---------- FUNCTION: Run with given number of workers ----------
def run_with_workers(num_workers):
    start = time.perf_counter()

    # Prepare input-output pairs
    tasks = []
    for root, _, files in os.walk(INPUT_DIR):
        for file in files:
            if file.lower().endswith((".jpg", ".jpeg", ".png")):
                input_path = os.path.join(root, file)
                rel_path = os.path.relpath(root, INPUT_DIR)
                output_path = os.path.join(OUTPUT_DIR, f"{num_workers}_workers", rel_path, file)
                tasks.append((input_path, output_path))

    # Run parallel processing
    with mp.Pool(processes=num_workers) as pool:
        pool.map(process_image, tasks)

    end = time.perf_counter()
    return end - start

# ---------- MAIN ----------
if __name__ == "__main__":
    mp.set_start_method("spawn", force=True)

    worker_counts = [1, 2, 4, 8]
    times = {}

    print("Running Parallel Processing Benchmarks...\n")

    for workers in worker_counts:
        t = run_with_workers(workers)
        times[workers] = t
        print(f"Workers: {workers} | Time: {t:.2f}s")

    # ---------- SPEEDUP TABLE ----------
    base_time = times[1]
    print("\nWorkers | Time (s) | Speedup")
    print("-------- | -------- | -------")
    for w in worker_counts:
        speedup = base_time / times[w]
        print(f"{w:<7} | {times[w]:<8.2f} | {speedup:.2f}x")

