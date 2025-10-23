from __future__ import annotations

def add(a: float, b: float) -> float:
    return a + b

def fibo(n: int) -> list[int]:
    if n < 0:
        raise ValueError("n must be >= 0")
    seq = [0, 1]
    if n == 0:
        return [0]
    if n == 1:
        return seq[:2]
    for _ in range(2, n + 1):
        seq.append(seq[-1] + seq[-2])
    return seq
