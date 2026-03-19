# Day 19 PM — Part C: Interview Ready

## Q1 — PMF vs PDF

| | **PMF** (Probability Mass Function) | **PDF** (Probability Density Function) |
|---|-------------------------------------|----------------------------------------|
| **For** | **Discrete** random variables (integers, counts) | **Continuous** random variables |
| **Value** | **P(X = k)** — actual probability | **f(x)** — not P(X=x); **density** |
| **Rule** | Sum over all outcomes **= 1** | Integral over ℝ **= 1**; P(a ≤ X ≤ b) = ∫ₐᵇ f(x)dx |

Example: Binomial X ~ Bin(n,p) has PMF. Normal X ~ N(μ,σ²) has PDF; P(X = 3.14) = 0 for continuous X.

## Q2 (Coding) — Probability from frequencies (relative frequency)

```python
def prob_from_frequencies(counts: dict[str, int], event: str) -> float:
    total = sum(counts.values())
    if total == 0:
        raise ValueError("no observations")
    return counts.get(event, 0) / total


# Example: weather last month
freq = {"sunny": 18, "rainy": 9, "cloudy": 3}
print(prob_from_frequencies(freq, "sunny"))  # 18/30 = 0.6
```

This is the **empirical / relative frequency** estimate of P(event).

## Q3 — Central Limit Theorem (CLT) and ML

**CLT (informally):** The mean of many independent draws (with finite variance), scaled properly, tends toward a **normal** distribution — even if the original variable is not normal.

**Why it matters in ML:**

- Justifies treating **sample means** and many **estimators** as approximately normal for large n → **confidence intervals**, **hypothesis tests** on means.
- Explains why **errors aggregated** over many examples often look Gaussian-ish.
- Underpins stability of **stochastic optimization** (noisy gradients averaged over batches).

Without CLT, much of classical statistical inference used around models would be harder to justify.
