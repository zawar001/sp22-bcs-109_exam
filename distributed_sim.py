import os
import time
import multiprocessing as mp
from PIL import Image, ImageDraw

INPUT_DIR = "input_images"
OUTPUT_DIR = "output_distributed"
WATERMARK_TEXT = "ZAWAR"
SIZE = (128, 128)
SEQUENTIAL_BASELINE = 2.39 # replace with your real sequential time in seconds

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

# ---------- NODE WORKER ----------
def node_worker(node_id, image_subset, output_dir, return_dict):
    start = time.perf_counter()
    count = 0
    for input_path, output_path in image_subset:
        try:
            process_image(input_path, output_path)
            count += 1
        except Exception as e:
            print(f"Node {node_id}: Error on {input_path} -> {e}")
    end = time.perf_counter()
    elapsed = end - start
    return_dict[node_id] = (count, elapsed)
    print(f"Node {node_id} processed {count} images in {elapsed:.2f}s")

# ---------- MAIN ----------
if __name__ == "__main__":
    mp.set_start_method("spawn", force=True)

    # Gather all input-output pairs
    all_images = []
    for root, _, files in os.walk(INPUT_DIR):
        for file in files:
            if file.lower().endswith((".jpg", ".jpeg", ".png")):
                input_path = os.path.join(root, file)
                rel_path = os.path.relpath(root, INPUT_DIR)
                output_path = os.path.join(OUTPUT_DIR, rel_path, file)
                all_images.append((input_path, output_path))

    total_images = len(all_images)
    half = total_images // 2
    node1_data = all_images[:half]
    node2_data = all_images[half:]

    # Shared dictionary for node timing
    manager = mp.Manager()
    return_dict = manager.dict()

    print(f"Starting distributed simulation on 2 nodes ({total_images} total images)...\n")

    total_start = time.perf_counter()

    # Two “nodes” (processes)
    p1 = mp.Process(target=node_worker, args=(1, node1_data, OUTPUT_DIR, return_dict))
    p2 = mp.Process(target=node_worker, args=(2, node2_data, OUTPUT_DIR, return_dict))

    p1.start()
    p2.start()
    p1.join()
    p2.join()

    total_end = time.perf_counter()
    total_time = total_end - total_start

    # Collect results
    node1_count, node1_time = return_dict.get(1, (0, 0))
    node2_count, node2_time = return_dict.get(2, (0, 0))

    efficiency = SEQUENTIAL_BASELINE / total_time if total_time > 0 else 0

    print("\n----- SUMMARY -----")
    print(f"Node 1 processed {node1_count} images in {node1_time:.2f}s")
    print(f"Node 2 processed {node2_count} images in {node2_time:.2f}s")
    print(f"Total distributed time: {total_time:.2f}s")
    print(f"Efficiency: {efficiency:.2f}x over sequential ({SEQUENTIAL_BASELINE:.2f}s baseline)")

