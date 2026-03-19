# Day 20 PM — Part C (Interview Ready)

## Q1 — Difference between normal distribution and standard normal distribution

- **Normal distribution**: any Gaussian with parameters `N(mu, sigma^2)`.
  - mean = `mu`
  - standard deviation = `sigma`
- **Standard normal distribution**: the special case `N(0, 1)`.
  - mean = 0
  - standard deviation = 1

You get a standard normal variable by standardizing:
`Z = (X - mu) / sigma`.

## Q2 (Coding) — `z_score(x, mean, std)` and apply on a dataset

```python
def z_score(x, mean, std):
    if std == 0:
        return 0.0
    return (x - mean) / std

data = [10, 12, 9]
mu = 10.3333
sd = 1.2472
z_vals = [z_score(x, mu, sd) for x in data]
print(z_vals)
```

Interpretation: each Z value tells how many standard deviations the original value is away from the mean.

## Q3 — What is hypothesis testing? (null/alternative, p-value, significance level)

**Hypothesis testing** is a method to decide whether evidence from data is strong enough to challenge a default assumption (hypothesis).

- **Null hypothesis (H0)**: the default claim (example: the mean equals some value `mu0`).
- **Alternative hypothesis (H1)**: what we consider if H0 is unlikely (example: the mean is different from `mu0`).
- **p-value**: probability (under H0) of observing a test statistic at least as extreme as what we got.
- **Significance level (alpha, alpha = 0.05)**: threshold for “extreme enough”.
  - If `p-value < alpha`, reject H0.
  - Otherwise, fail to reject H0.

