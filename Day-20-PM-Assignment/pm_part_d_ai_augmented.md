# Day 20 PM — Part D (AI-Augmented)

## 1. Prompt used

> "Explain normal distribution, Z-score, and hypothesis testing with a simple Python example."

## 2. AI-style output (documented)

Normal distribution is a bell-shaped distribution described by mean `mu` and standard deviation `sigma`.
Standardization converts any normal variable `X ~ N(mu, sigma^2)` into a standard normal variable `Z ~ N(0, 1)` using:

`Z = (X - mu) / sigma`

Hypothesis testing (example idea):
If you want to test whether the mean equals `mu0`, you compute a test statistic (often a Z-statistic when sigma is known) and then convert it to a p-value.
At significance level `alpha` (like 0.05), you reject H0 if `p-value < alpha`.

Example Python (Z-score + one-sample Z test):

```python
import math

def z_score(x, mu, sigma):
    return (x - mu) / sigma

def normal_cdf(z):
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))

def p_value_two_tailed(z):
    return 2.0 * (1.0 - normal_cdf(abs(z)))

# Suppose sigma is known
sample_mean = 1.2
mu0 = 1.0
sigma = 2.0
n = 100

z = (sample_mean - mu0) / (sigma / math.sqrt(n))
p = p_value_two_tailed(z)
alpha = 0.05

print("z:", z, "p-value:", p, "reject?", p < alpha)
```

## 3. Evaluation

- **Are the explanation correct?** Yes. It matches the standard definitions of normal distribution, Z-score, and the general p-value + alpha decision rule.
- **Is the code logically structured and runnable?** Yes. The functions are consistent and the example computes Z and p-value with `erf`-based normal CDF.

