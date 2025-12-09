# Benchmark: `std::vector` with and without `reserve()`

This project demonstrates the performance impact of using `std::vector::reserve()` when pushing a large number of elements.

---

## 📖 Overview

When you initialize a `std::vector` and continuously `push_back` a large number of values **without** calling `reserve()`, the process is slower.  
Each time the vector’s size reaches its capacity, it must:

1. Dynamically reallocate a larger contiguous block of memory.
2. Copy or move all existing elements into the new memory.

This repeated reallocation adds overhead and slows down execution.

By contrast, calling `reserve(N)` right after initialization avoids this problem:

- `reserve(N)` allocates raw storage sufficient for at least `N * sizeof(T)` bytes (plus allocator overhead).
- It ensures the vector has capacity for at least `N` elements.
- It does **not** construct any objects. Elements are only created when you `push_back` or `emplace_back`.

---

## 🧪 Demo Results

All runtimes were measured in **seconds**.

| Vector Size | Without Reserve (Max / Min / Avg) | With Reserve (Max / Min / Avg) |
|-------------|-----------------------------------|--------------------------------|
| **1**       | 2.09e‑07 / 1.25e‑07 / 1.67e‑07    | 8.4e‑08 / 4.2e‑08 / 5.86e‑08   |
| **100**     | 2.458e‑06 / 2.292e‑06 / 2.358e‑06 | 1.67e‑07 / 1.25e‑07 / 1.5e‑07  |
| **100,000** | 1.495e‑04 / 1.368e‑04 / 1.419e‑04 | 9.375e‑05 / 7.504e‑05 / 8.179e‑05 |
| **100M**    | 0.358 / 0.231 / 0.264             | 0.100 / 0.091 / 0.095          |

---

## 🔑 Takeaway

If you know in advance how many elements you’ll insert, calling `reserve(N)` can dramatically reduce runtime by avoiding repeated reallocations.  
It’s a small change that can make a big difference in performance.

---

## 🚀 How to Run

Compile the benchmark programs:

```bash
g++ -std=c++20 -O2 test_without_reserve.cpp -o test_without_reserve
g++ -std=c++20 -O2 test_with_reserve.cpp -o test_with_reserve
./run_benchmark.py
