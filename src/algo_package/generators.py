from __future__ import annotations

import random


def generate_random(size: int, seed: int | None = None, max_val: int = 1000) -> list:
    if seed is not None: random.seed(seed)
    return [random.randint(-max_val, max_val) for _ in range(size)]

def generate_sorted(size: int, seed: int | None = None, max_val: int = 1000) -> list:
    if seed is not None: random.seed(seed)
    return sorted([random.randint(-max_val, max_val) for _ in range(size)])

def generate_reversed(size: int, seed: int | None = None, max_val: int = 1000) -> list:
    if seed is not None: random.seed(seed)
    return sorted([random.randint(-max_val, max_val) for _ in range(size)], reverse=True)

def generate_almost_sorted(size: int, seed: int | None = None, max_val: int = 1000) -> list:
    if seed is not None: random.seed(seed)
    arr = sorted([random.randint(-max_val, max_val) for _ in range(size)])
    swaps = max(1, size // 20)
    for _ in range(swaps):
        i = random.randint(0, size - 2)
        arr[i], arr[i+1] = arr[i+1], arr[i]
    return arr

def generate_duplicates(size: int, seed: int | None = None) -> list:
    if seed is not None: random.seed(seed)
    return [random.randint(-10, 10) for _ in range(size)]