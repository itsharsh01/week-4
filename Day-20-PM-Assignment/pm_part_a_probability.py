"""
Day 20 PM — Part A

Normal distribution dataset + manual descriptive statistics + Z-score
standardization + outlier detection + one-sample Z hypothesis test with
false-positive simulation.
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


def variance_manual(x, ddof=0):
    mu = mean_manual(x)
    n = len(x)
    acc = 0.0
    for v in x:
        diff = float(v) - mu
        acc += diff * diff
    denom = n - ddof
    if denom <= 0:
        raise ValueError("invalid ddof for given data length")
    return acc / denom


def std_manual(x, ddof=0):
    return math.sqrt(variance_manual(x, ddof=ddof))


def median_manual(x):
    if not x:
        raise ValueError("empty data")
    s = sorted([float(v) for v in x])
    n = len(s)
    mid = n // 2
    if n % 2 == 1:
        return s[mid]
    return (s[mid - 1] + s[mid]) / 2.0


def z_score(x, mean, std):
    if std == 0:
        return 0.0
    return (float(x) - float(mean)) / float(std)


def normal_cdf(z):
    # Standard normal CDF using erf (manual, no scipy).
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def two_sided_p_value_from_z(z):
    # two-tailed p-value for standard normal
    az = abs(z)
    return 2.0 * (1.0 - normal_cdf(az))


def one_sample_z_test(sample, mu0, sigma_known, alpha=0.05):
    n = len(sample)
    xbar = mean_manual(sample)
    # Z-statistic with known population sigma.
    z = (xbar - mu0) / (sigma_known / math.sqrt(n))
    p_value = two_sided_p_value_from_z(z)
    reject = p_value < alpha
    return {
        "n": n,
        "xbar": xbar,
        "mu0": mu0,
        "sigma_known": sigma_known,
        "z_statistic": z,
        "p_value": p_value,
        "alpha": alpha,
        "reject_null": reject,
    }


def main():
    rng = np.random.default_rng(42)

    # 1. Generate dataset size=1000 from a normal distribution
    n = 1000
    mu_true = 1.0
    sigma_true = 2.0
    data = rng.normal(loc=mu_true, scale=sigma_true, size=n)
    data_list = [float(v) for v in data]

    mean_v = mean_manual(data_list)
    var_v = variance_manual(data_list, ddof=0)
    std_v = math.sqrt(var_v)

    print("1) Normal dataset (n=1000) from N(mu_true, sigma_true)")
    print(f"   mean={mean_v:.4f}, variance={var_v:.4f}, std={std_v:.4f}")

    fig, ax = plt.subplots()
    ax.hist(data_list, bins=40, density=True, color="steelblue", alpha=0.8, edgecolor="white")
    ax.set_title("Histogram of N(mu_true, sigma_true) samples (n=1000)")
    ax.set_xlabel("x")
    ax.set_ylabel("Density")
    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "pm20_normal_histogram.png"), dpi=120)
    plt.close(fig)
    print("   Saved plot: outputs/pm20_normal_histogram.png")

    # 2. Convert to standard normal distribution using Z-score
    z_values = []
    for x in data_list:
        z_values.append(z_score(x, mean_v, std_v))

    mean_z = mean_manual(z_values)
    std_z = std_manual(z_values, ddof=0)

    print("\n2) Standardization to Z-scores")
    print(f"   mean(Z)={mean_z:.4f} (should be close to 0)")
    print(f"   std(Z) ={std_z:.4f} (should be close to 1)")

    fig, ax = plt.subplots()
    ax.hist(z_values, bins=40, density=True, color="seagreen", alpha=0.8, edgecolor="white")
    ax.set_title("Histogram of Z-scores (standardized data)")
    ax.set_xlabel("Z")
    ax.set_ylabel("Density")
    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "pm20_zscore_histogram.png"), dpi=120)
    plt.close(fig)
    print("   Saved plot: outputs/pm20_zscore_histogram.png")

    # 3. Student marks: mean/median/variance/std + outliers by |Z| threshold
    # Create synthetic marks with slight right skew.
    marks = []
    for _ in range(500):
        marks.append(rng.normal(loc=70, scale=12))
    for _ in range(500):
        marks.append(rng.normal(loc=80, scale=8))
    marks = [min(100.0, max(0.0, float(m))) for m in marks]

    mean_m = mean_manual(marks)
    median_m = median_manual(marks)
    std_m = std_manual(marks, ddof=0)
    var_m = variance_manual(marks, ddof=0)

    threshold = 2.0  # assignment says |Z| > 2 or 3; use 2 here.
    outliers = []
    for m in marks:
        z = z_score(m, mean_m, std_m)
        if abs(z) > threshold:
            outliers.append(m)

    print("\n3) Student marks (synthetic)")
    print(f"   mean={mean_m:.2f}, median={median_m:.2f}, variance={var_m:.2f}, std={std_m:.2f}")
    print(f"   Outlier threshold: |Z| > {threshold}")
    print(f"   Outliers found: {len(outliers)} out of {len(marks)}")

    # 4. One-sample hypothesis test (Z-test with known sigma)
    # H0: mu = mu0
    mu0 = 0.0
    alpha = 0.05
    result = one_sample_z_test(data_list, mu0=mu0, sigma_known=sigma_true, alpha=alpha)
    print("\n4) One-sample Z hypothesis test")
    print(f"   H0: mu = {mu0}")
    print(f"   Z = {result['z_statistic']:.4f}, p-value = {result['p_value']:.6f}, alpha = {alpha}")
    print(f"   Reject H0? {result['reject_null']}")
    print("   Conclusion: " + ("Reject H0 (evidence mean differs)" if result["reject_null"] else "Do not reject H0"))

    # 5. Simulate false positive rate under H0 true
    # Under H0 true: sample from N(mu0, sigma_true)
    simulations = 1000
    sample_size = 1000
    reject_count = 0
    for i in range(simulations):
        sim_sample = rng.normal(loc=mu0, scale=sigma_true, size=sample_size)
        sim_list = [float(v) for v in sim_sample]
        sim_res = one_sample_z_test(sim_list, mu0=mu0, sigma_known=sigma_true, alpha=alpha)
        if sim_res["reject_null"]:
            reject_count += 1

    false_positive_rate = reject_count / simulations
    print("\n5) False positive simulation (H0 true)")
    print(f"   Simulations={simulations}, alpha={alpha}")
    print(f"   Reject count={reject_count}")
    print(f"   False positive rate={false_positive_rate:.4f} (should be near alpha)")


if __name__ == "__main__":
    main()

