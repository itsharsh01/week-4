"""
Day 19 AM — Part A: Concept Application
Loops, higher-order functions, list comprehension, std dev vs NumPy.
"""
from __future__ import annotations

from functools import reduce
import math
import operator

import numpy as np

# ---------------------------------------------------------------------------
# 1. Loops: mean, median, variance
# ---------------------------------------------------------------------------


def mean_loop(numbers: list[float]) -> float:
    if not numbers:
        raise ValueError("empty list")
    total = 0.0
    for x in numbers:
        total += x
    return total / len(numbers)


def median_loop(numbers: list[float]) -> float:
    if not numbers:
        raise ValueError("empty list")
    sorted_nums = sorted(numbers)
    n = len(sorted_nums)
    mid = n // 2
    if n % 2 == 1:
        return float(sorted_nums[mid])
    return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2.0


def variance_loop(numbers: list[float], sample: bool = False) -> float:
    """Population variance by default; set sample=True for sample variance (ddof=1)."""
    if not numbers:
        raise ValueError("empty list")
    m = mean_loop(numbers)
    acc = 0.0
    for x in numbers:
        acc += (x - m) ** 2
    denom = len(numbers) - 1 if sample else len(numbers)
    return acc / denom


# ---------------------------------------------------------------------------
# 2. Higher-order: map, filter, reduce
# ---------------------------------------------------------------------------


def mean_hof(numbers: list[float]) -> float:
    if not numbers:
        raise ValueError("empty list")
    return reduce(operator.add, numbers) / len(numbers)


def median_hof(numbers: list[float]) -> float:
    """Median needs ordering; we use sorted() then reduce-style middle pick."""
    if not numbers:
        raise ValueError("empty list")
    sn = sorted(numbers)
    n = len(sn)
    mid = n // 2
    if n % 2 == 1:
        return float(sn[mid])
    return (sn[mid - 1] + sn[mid]) / 2.0


def variance_hof(numbers: list[float], sample: bool = False) -> float:
    m = mean_hof(numbers)
    squared_devs = map(lambda x: (x - m) ** 2, numbers)
    ss = reduce(operator.add, squared_devs)
    denom = len(numbers) - 1 if sample else len(numbers)
    return ss / denom


# ---------------------------------------------------------------------------
# 3. Student marks: filter above average; grades via list comprehension
# ---------------------------------------------------------------------------

STUDENT_MARKS = [
    ("Anya", 88),
    ("Ben", 72),
    ("Chloe", 91),
    ("Dan", 65),
    ("Eva", 79),
    ("Finn", 54),
    ("Gia", 83),
    ("Hugo", 70),
]


def students_above_average(
    students: list[tuple[str, float]],
) -> list[tuple[str, float]]:
    marks = [m for _, m in students]
    avg = mean_loop(marks)
    return list(filter(lambda s: s[1] > avg, students))


def grades_list_comprehension(students: list[tuple[str, float]]) -> list[tuple[str, str]]:
    """A >= 85, B >= 70, else C."""
    return [(name, "A" if m >= 85 else "B" if m >= 70 else "C") for name, m in students]


# ---------------------------------------------------------------------------
# 4. Standard deviation + NumPy check
# ---------------------------------------------------------------------------


def std_loop(numbers: list[float], sample: bool = False) -> float:
    return math.sqrt(variance_loop(numbers, sample=sample))


def verify_std_with_numpy(numbers: list[float], sample: bool = False) -> None:
    ours = std_loop(numbers, sample=sample)
    np_std = float(np.std(numbers, ddof=1 if sample else 0))
    print(f"Our std: {ours:.10f}")
    print(f"NumPy std: {np_std:.10f}")
    print(f"Match (approx): {math.isclose(ours, np_std, rel_tol=1e-9)}")


# ---------------------------------------------------------------------------
# 5. Groups A and B
# ---------------------------------------------------------------------------

A = [12, 23, 3, 34, 45, 56, 5]
B = [12, 1, 3, 1, 1, 2, 3, 4, 5, 3, 4]


def summarize_two_groups(g1: list[float], g2: list[float]) -> None:
    m1, m2 = mean_loop(g1), mean_loop(g2)
    v1, v2 = variance_loop(g1), variance_loop(g2)
    print("Group A: mean =", m1, ", variance =", v1)
    print("Group B: mean =", m2, ", variance =", v2)
    print("Difference in means (A - B):", m1 - m2)


if __name__ == "__main__":
    nums = [2.0, 4.0, 6.0, 8.0, 10.0]
    print("=== Loops ===")
    print("mean:", mean_loop(nums), "median:", median_loop(nums), "var:", variance_loop(nums))
    print("=== HOF ===")
    print("mean:", mean_hof(nums), "median:", median_hof(nums), "var:", variance_hof(nums))
    print("=== Above-average students ===")
    for s in students_above_average(STUDENT_MARKS):
        print(s)
    print("=== Grades (list comprehension) ===")
    for row in grades_list_comprehension(STUDENT_MARKS):
        print(row)
    print("=== Std vs NumPy ===")
    verify_std_with_numpy(nums)
    print("=== Groups A & B ===")
    summarize_two_groups(A, B)
