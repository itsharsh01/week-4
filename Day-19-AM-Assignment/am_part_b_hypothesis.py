"""
Day 19 AM — Part B: Stretch — two_sample_t_test
Welch's t-test (unequal variances). Interprets at alpha = 0.05.
"""
from __future__ import annotations

import math

from scipy import stats


def two_sample_t_test(sample1: list[float], sample2: list[float], alpha: float = 0.05) -> dict:
    """
    1. Mean and variance of both samples (population variance of sample for t-test).
    2. Welch t-statistic and approximate degrees of freedom.
    3. Two-tailed p-value; reject H0 (means equal) if p < alpha.
    """
    n1, n2 = len(sample1), len(sample2)
    if n1 < 2 or n2 < 2:
        raise ValueError("each sample needs at least 2 observations")

    mean1 = sum(sample1) / n1
    mean2 = sum(sample2) / n2
    var1 = sum((x - mean1) ** 2 for x in sample1) / (n1 - 1)
    var2 = sum((x - mean2) ** 2 for x in sample2) / (n2 - 1)

    se = math.sqrt(var1 / n1 + var2 / n2)
    if se == 0:
        t_stat = float("inf") if mean1 != mean2 else 0.0
        df = n1 + n2 - 2
    else:
        t_stat = (mean1 - mean2) / se
        # Welch–Satterthwaite degrees of freedom
        num = (var1 / n1 + var2 / n2) ** 2
        den = (var1 / n1) ** 2 / (n1 - 1) + (var2 / n2) ** 2 / (n2 - 1)
        df = num / den

    # two-tailed p-value (Welch)
    p_value = float(2 * stats.t.sf(abs(t_stat), df))

    reject = p_value < alpha
    scipy_t, scipy_p = stats.ttest_ind(sample1, sample2, equal_var=False)

    return {
        "mean1": mean1,
        "mean2": mean2,
        "var1_sample": var1,
        "var2_sample": var2,
        "t_statistic": t_stat,
        "df": df,
        "p_value": p_value,
        "alpha": alpha,
        "reject_null": reject,
        "conclusion": (
            "Reject H0: means are significantly different at the given alpha."
            if reject
            else "Do not reject H0: no significant difference in means at the given alpha."
        ),
        "scipy_t_check": float(scipy_t),
        "scipy_p_check": float(scipy_p),
    }


if __name__ == "__main__":
    A = [12, 23, 3, 34, 45, 56, 5]
    B = [12, 1, 3, 1, 1, 2, 3, 4, 5, 3, 4]

    print("Synthetic / assignment groups A vs B")
    r = two_sample_t_test(A, B)
    for k, v in r.items():
        print(f"  {k}: {v}")

    print("\nSynthetic: same distribution (should usually not reject)")
    import random

    random.seed(42)
    s1 = [random.gauss(10, 2) for _ in range(30)]
    s2 = [random.gauss(10.5, 2) for _ in range(30)]
    r2 = two_sample_t_test(s1, s2)
    print("  p_value:", r2["p_value"], "|", r2["conclusion"])
