# SP22-BCS-109 — Parallel & Distributed Computing Midterm

**Student:** Zawar Ahmed Farooqi (SP22-BCS-109)
**Course:** Parallel & Distributed Computing
**System Used:** macOS (Apple M1, Python 3.12, Pillow, Multiprocessing)

---

## 📁 Folder Structure

```
sp22-bcs-109_exam/
├── sequential_process.py
├── parallel_process.py
├── distributed_sim.py
├── report.txt / report.pdf
└── sample_output/
    ├── output_seq/
    ├── output_parallel/
    └── output_distributed/
```

---

## ⚙️ Task Overview

| Task       | Script                    | Description                                                                                                                 |
| ---------- | ------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| **Task 1** | `sequential_process.py`   | Processes all images sequentially — resize to 128×128 and add watermark.                                                    |
| **Task 2** | `parallel_process.py`     | Uses `multiprocessing.Pool` to perform parallel preprocessing with 1, 2, 4, and 8 workers. Prints timing and speedup table. |
| **Task 3** | `distributed_sim.py`      | Simulates distributed execution on two nodes using `multiprocessing.Manager()` to share results.                            |
| **Task 4** | `report.txt / report.pdf` | Summarizes execution times, best configuration, and performance analysis.                                                   |

---

## 🚀 How to Run

1. Activate Python environment (if any):

   ```bash
   source .venv/bin/activate
   ```
2. Install required dependency:

   ```bash
   pip install Pillow
   ```
3. Run each task from the main folder:

   ```bash
   python3 sequential_process.py
   python3 parallel_process.py
   python3 distributed_sim.py
   ```
4. Check results in `sample_output/`:

   * `output_seq/`
   * `output_parallel/`
   * `output_distributed/`

---

## 📊 Example Output

```
Sequential Processing Time: 2.39s
Node 1 processed 47 images in 0.07s
Node 2 processed 47 images in 0.07s
Total distributed time: 0.14s
Efficiency: 17.68× over sequential
```

---

## 💡 Key Insight

Parallel and distributed processing significantly reduced total execution time by using multiple CPU cores efficiently. The **4-worker configuration** gave the best speedup, while increasing to 8 workers caused overhead due to process creation and I/O contention.

---

**Prepared by:**
**Zawar Ahmed Farooqi (SP22-BCS-109)**
