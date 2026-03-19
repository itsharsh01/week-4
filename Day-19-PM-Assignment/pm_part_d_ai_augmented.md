# Day 19 PM — Part D: AI-Augmented Task

## 1. Prompt used

> Explain probability distributions (normal, uniform, binomial) with Python visualizations.

## 2. Documented output (summary)

- **Normal:** Bell curve; characterized by mean μ and variance σ²; examples: measurement noise, biological traits. Visual: histogram of `np.random.normal` + overlay PDF curve.
- **Uniform:** Constant probability on an interval [a,b]; every outcome in range equally likely. Visual: flat histogram of `np.random.uniform(a,b,n)`.
- **Binomial:** Number of successes in n independent trials with probability p each. Discrete; PMF as bar plot for k = 0,…,n.

Typical code pattern: `plt.hist(..., density=True)` or `plt.bar` for PMF.

## 3. Evaluation

| Criterion | Assessment |
|-----------|------------|
| Explanations correct? | **Yes** — normal/uniform/binomial roles and parameters are standard. |
| Visualizations meaningful and accurate? | **Yes** — histograms for continuous draws and bar chart for binomial PMF match how these distributions are taught; density=True aligns PDF/histogram comparison for normal/uniform. |

**Caveat:** Binomial is discrete; bar plot (PMF) is the right viz; using only a histogram of *samples* is also valid but PMF plot is clearer for teaching.
