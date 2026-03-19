"""
Day 19 PM — Part A: Normal sample, PMF, manual PDF, descriptive stats, coin toss.
"""
from __future__ import annotations

import math
from collections import Counter

import matplotlib.pyplot as plt
import numpy as np

import os

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs")
os.makedirs(OUT_DIR, exist_ok=True)


def main() -> None:
    rng = np.random.default_rng(42)

    # 1. Synthetic N(0, 1), n=1000
    n = 1000
    data = rng.normal(loc=0.0, scale=1.0, size=n)
    mean_v = float(np.mean(data))
    var_v = float(np.var(data, ddof=0))
    std_v = float(np.std(data, ddof=0))
    print("1. Normal(0,1), n=1000")
    print(f"   mean={mean_v:.4f}, variance={var_v:.4f}, std={std_v:.4f}")

    fig, ax = plt.subplots()
    ax.hist(data, bins=40, density=True, alpha=0.7, color="steelblue", edgecolor="white")
    ax.set_title("Histogram of 1000 samples ~ N(0,1)")
    ax.set_xlabel("x")
    ax.set_ylabel("Density")
    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "pm_normal_histogram.png"), dpi=120)
    plt.close()
    print("   Saved:", os.path.join(OUT_DIR, "pm_normal_histogram.png"))
    print("   Shape: bell-like, centered near 0 (CLT / normal draw).")

    # 2. Binomial PMF, n trials, p success prob
    n_trials, p = 10, 0.4

    def binom_pmf(k: int, n: int, p: float) -> float:
        from math import comb

        return comb(n, k) * (p**k) * ((1 - p) ** (n - k))

    ks = list(range(n_trials + 1))
    pmf_vals = [binom_pmf(k, n_trials, p) for k in ks]
    total_p = sum(pmf_vals)
    print(f"\n2. Binomial PMF (n={n_trials}, p={p})")
    print(f"   Sum of probabilities = {total_p:.12f} (should be 1.0)")

    fig, ax = plt.subplots()
    ax.bar(ks, pmf_vals, color="coral", edgecolor="darkred")
    ax.set_title(f"Binomial PMF n={n_trials}, p={p}")
    ax.set_xlabel("k")
    ax.set_ylabel("P(X=k)")
    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "pm_binomial_pmf.png"), dpi=120)
    plt.close()

    # 3. Normal PDF manually (no scipy.stats.norm.pdf)
    def normal_pdf(x: float, mu: float, sigma: float) -> float:
        return (1.0 / (sigma * math.sqrt(2 * math.pi))) * math.exp(
            -0.5 * ((x - mu) / sigma) ** 2
        )

    xs = np.linspace(-4, 4, 200)
    pdf_manual = [normal_pdf(float(x), 0.0, 1.0) for x in xs]
    fig, ax = plt.subplots()
    ax.plot(xs, pdf_manual, "b-", lw=2, label="manual PDF N(0,1)")
    ax.set_title("Normal PDF (implemented manually)")
    ax.legend()
    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "pm_normal_pdf_manual.png"), dpi=120)
    plt.close()
    print("\n3. Manual normal PDF plotted for mu=0, sigma=1.")

    # 4. Mean, median, mode, skewness on a dataset (exam scores, slightly skewed)
    scores = (
        list(rng.integers(55, 76, size=200))
        + list(rng.integers(70, 86, size=500))
        + list(rng.integers(85, 101, size=300))
    )
    scores = [int(x) for x in scores]
    mean_s = sum(scores) / len(scores)
    sorted_s = sorted(scores)
    mid = len(sorted_s) // 2
    median_s = (
        sorted_s[mid]
        if len(sorted_s) % 2
        else (sorted_s[mid - 1] + sorted_s[mid]) / 2
    )
    mode_s = Counter(scores).most_common(1)[0][0]

    n_s = len(scores)
    m2 = sum((x - mean_s) ** 2 for x in scores) / n_s
    std_pop = math.sqrt(m2)
    m3 = sum((x - mean_s) ** 3 for x in scores) / n_s
    skew = m3 / (std_pop**3) if std_pop > 0 else 0.0

    print("\n4. Dataset (synthetic exam scores)")
    print(f"   mean={mean_s:.2f}, median={median_s}, mode={mode_s}")
    print(f"   skewness (moment): {skew:.4f}")
    if skew > 0.1:
        print("   Interpretation: right (positive) skew — tail toward higher values / mass left.")
    elif skew < -0.1:
        print("   Interpretation: left (negative) skew.")
    else:
        print("   Interpretation: roughly symmetric.")

    # 5. Coin toss 1000 times
    tosses = rng.random(1000) < 0.5
    heads = int(np.sum(tosses))
    p_hat = heads / 1000
    print(f"\n5. Coin toss n=1000: heads={heads}, estimated P(heads)={p_hat:.4f}")
    print(f"   Theoretical P(heads)=0.5; difference={abs(p_hat - 0.5):.4f}")


if __name__ == "__main__":
    main()
