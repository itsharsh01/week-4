# Day 19 AM — Part D: AI-Augmented Task

## 1. Prompt used

> Explain descriptive statistics and hypothesis testing with a Python example using real-world data.

## 2. Documented output (representative summary)

*Descriptive statistics* summarize data: **mean** (average), **median** (middle), **spread** (variance, standard deviation), **range**, sometimes **quartiles**. Example: daily step counts for 30 days — mean steps, std dev, min/max.

*Hypothesis testing* compares a claim to data. Example: **H₀:** mean steps before and after a fitness program are equal. Take two samples (before/after), run a **two-sample t-test**, get a **p-value**. If p < 0.05, reject H₀ and conclude a significant change.

Example sketch:

```python
import numpy as np
from scipy import stats
before = np.random.normal(6000, 800, 40)
after = np.random.normal(7200, 900, 40)
print("Before mean:", before.mean(), "After mean:", after.mean())
t_stat, p = stats.ttest_ind(before, after)
print("p-value:", p)
```

## 3. Evaluation

| Criterion | Assessment |
|-----------|------------|
| Explanation clear and correct? | **Yes** — mean/median/variance and H₀/p-value/α are standard and correctly described. |
| Code logically structured and runnable? | **Yes** — imports, synthetic “before/after” data, `ttest_ind` is valid; in practice you’d use real paired or independent samples as appropriate. |

**Note:** For true “before/after” on the *same* people, a **paired t-test** (`ttest_rel`) is often more appropriate than independent samples; the independent-sample version is fine for illustrating the idea.
