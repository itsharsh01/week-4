"""
Day 20 PM — Part B (Stretch)

1) Compare Normal vs Standard Normal distributions (plots + explanation)
2) Hypothesis testing on two groups: difference in means + basic conclusion
3) Explain: when to standardize and why Z-score matters in ML
"""

from __future__ import annotations

import math
import os

import matplotlib.pyplot as plt
import numpy as np


OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs")
os.makedirs(OUT_DIR, exist_ok=True)


def mean_manual(x):
    total = 0.0
    n = len(x)
    for v in x:
        total += float(v)
    return total / n


def normal_cdf(z):
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def two_sided_p_value_from_z(z):
    return 2.0 * (1.0 - normal_cdf(abs(z)))


def main():
    rng = np.random.default_rng(123)
    alpha = 0.05

    # 1) Normal distribution vs Standard Normal distribution
    n = 5000
    mu_n = 5.0
    sigma_n = 2.0
    normal_data = rng.normal(loc=mu_n, scale=sigma_n, size=n)
    standard_data = rng.normal(loc=0.0, scale=1.0, size=n)

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))

    axes[0].hist(normal_data, bins=40, density=True, color="steelblue", alpha=0.8, edgecolor="white")
    axes[0].set_title(f"Normal: N({mu_n}, {sigma_n}^2)")
    axes[0].set_xlabel("x")
    axes[0].set_ylabel("Density")

    axes[1].hist(standard_data, bins=40, density=True, color="seagreen", alpha=0.8, edgecolor="white")
    axes[1].set_title("Standard Normal: N(0, 1)")
    axes[1].set_xlabel("Z")

    fig.suptitle("Normal vs Standard Normal (shape same, center/spread differ)")
    fig.tight_layout()
    path = os.path.join(OUT_DIR, "pm20_normal_vs_standard.png")
    fig.savefig(path, dpi=120)
    plt.close(fig)
    print("Saved plot:", os.path.join("outputs", "pm20_normal_vs_standard.png"))

    # 2) Hypothesis testing on two groups (basic: z-test on difference of means)
    n1 = 300
    n2 = 300
    sigma_known = 1.5
    mu1 = 1.0
    mu2 = 1.7  # different means so we can see a likely effect

    g1 = rng.normal(loc=mu1, scale=sigma_known, size=n1)
    g2 = rng.normal(loc=mu2, scale=sigma_known, size=n2)

    g1_list = [float(v) for v in g1]
    g2_list = [float(v) for v in g2]

    mean1 = mean_manual(g1_list)
    mean2 = mean_manual(g2_list)
    diff = mean1 - mean2

    # Known, equal variance z-test for difference in means
    se = sigma_known * math.sqrt((1.0 / n1) + (1.0 / n2))
    z = diff / se
    p_value = two_sided_p_value_from_z(z)
    reject = p_value < alpha

    print("\n2) Two-group hypothesis testing (basic comparison)")
    print(f"   Group1 mean={mean1:.4f}, Group2 mean={mean2:.4f}, diff(mean1-mean2)={diff:.4f}")
    print(f"   Z={z:.4f}, p-value={p_value:.6f}, alpha={alpha}")
    print("   Conclusion: " + ("Reject H0 (means likely different)" if reject else "Do not reject H0"))

    # 3) Explain why standardize (Z-score important in ML)
    print("\n3) Explanation notes")
    print("- Standardize when features are on different scales (so learning is not biased by magnitude).")
    print("- Z-score helps interpret values in standard deviations and improves optimizer behavior.")


if __name__ == "__main__":
    main()

