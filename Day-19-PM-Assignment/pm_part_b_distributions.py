"""
Day 19 PM — Part B: Compare Normal vs Uniform — shape, spread, central tendency.
"""
from __future__ import annotations

import os

import matplotlib.pyplot as plt
import numpy as np

OUT_DIR = os.path.join(os.path.dirname(__file__), "outputs")
os.makedirs(OUT_DIR, exist_ok=True)


def main() -> None:
    rng = np.random.default_rng(7)
    n = 5000

    normal = rng.normal(loc=0.0, scale=1.0, size=n)
    uniform = rng.uniform(low=-3.0, high=3.0, size=n)

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))

    axes[0].hist(normal, bins=50, density=True, color="steelblue", alpha=0.8, edgecolor="white")
    axes[0].axvline(np.mean(normal), color="red", ls="--", label=f"mean={np.mean(normal):.3f}")
    axes[0].set_title("Normal ~ N(0,1)")
    axes[0].legend()

    axes[1].hist(uniform, bins=40, density=True, color="seagreen", alpha=0.8, edgecolor="white")
    axes[1].axvline(np.mean(uniform), color="red", ls="--", label=f"mean={np.mean(uniform):.3f}")
    axes[1].set_title("Uniform on [-3, 3]")
    axes[1].legend()

    fig.suptitle("Shape & spread: bell vs flat; similar range here")
    fig.tight_layout()
    path = os.path.join(OUT_DIR, "pm_normal_vs_uniform.png")
    fig.savefig(path, dpi=120)
    plt.close()
    print("Saved:", path)
    print("\nComparison (summary for write-up):")
    print("- Shape: Normal is bell-shaped; Uniform is flat between bounds.")
    print("- Spread: Normal has infinite support (tails); Uniform is bounded.")
    print("- Central tendency: Normal mean ~ median (symmetric); Uniform mean ~ midpoint of [a,b].")
    print("\nWhen to use which (real-world):")
    print("- Normal: measurement error, heights, many averages (CLT).")
    print("- Uniform: unknown but bounded outcomes (e.g. random timestamp in an interval), priors.")


if __name__ == "__main__":
    main()
