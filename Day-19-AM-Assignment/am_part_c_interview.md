# Day 19 AM — Part C: Interview Ready

## Q1 — Loops vs list comprehension vs higher-order functions

| Tool | What it is | When to use |
|------|------------|-------------|
| **Loops** (`for` / `while`) | Step-by-step control flow | Side effects, complex branching, readability when logic is long |
| **List comprehension** | `[expr for x in seq if cond]` — builds a list in one expression | Transform/filter sequences; concise, often faster than append loops |
| **Higher-order functions** (`map`, `filter`, `reduce`) | Pass functions as arguments | Functional style, chaining; `map`/`filter` are often replaced by comprehensions in modern Python; `reduce` for aggregations |

**Rule of thumb:** Prefer comprehensions for simple transforms; use explicit loops when the body is heavy or needs multiple exits; use `reduce` when you want a single accumulated value in a functional pipeline.

## Q2 (Coding) — Flatten nested list and remove evens

```python
def flatten_drop_evens(nested: list) -> list[int]:
    flat = [x for sub in nested for x in sub]
    return [x for x in flat if x % 2 != 0]


# Example
nested = [[1, 2, 3], [4, 5, 6], [7, 8]]
assert flatten_drop_evens(nested) == [1, 3, 5, 7]
```

## Q3 — Hypothesis testing: null hypothesis, p-value, significance level

**Hypothesis testing** is a framework to decide whether sample evidence contradicts a default claim about a population (e.g. “these two drugs have the same mean effect”).

- **Null hypothesis (H₀):** The “no effect / no difference” statement you try to find evidence *against* (e.g. “mean score Group A = mean score Group B”).
- **p-value:** Assuming H₀ is true, the probability of seeing a test statistic at least as extreme as the one observed. **Small p-value** → data would be rare under H₀ → evidence against H₀.
- **Significance level (α):** Threshold (often **0.05**). If **p < α**, we **reject H₀** at that level (conventionally “statistically significant”).

**Example:** You test whether a coin is fair (H₀: P(heads)=0.5). You flip 100 times, get 65 heads. The p-value for that outcome under H₀ is small; at α=0.05 you reject H₀ and conclude the coin may be biased.
