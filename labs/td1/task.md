# 🧪 Lab TD-01 — Measuring Technical Debt with Manual Metrics

> 💻 **Coding Lab** &nbsp;|&nbsp; 🗂️ Topic: Technical Debt · Code Metrics &nbsp;|&nbsp; 📐 Artifacts: Complexity Analysis · Duplication Report · Refactoring Plan

---

## 📖 Context

Before technical debt can be managed, it must be made visible. Two of the most practical metrics for spotting debt in existing code are **Cyclomatic Complexity** and **Code Duplication Ratio**. Both can be calculated manually — no tooling required — and both reveal very different kinds of problems.

In this lab you will analyse `shopping_cart.py`, a small but deliberately flawed Python module, and apply these two metrics to measure the technical debt it contains.

---

## 📐 Metric Reference

### Cyclomatic Complexity

Measures the number of independent execution paths through a function. Higher complexity means the function is harder to understand, test, and maintain.

```
Cyclomatic Complexity = Number of decision points + 1

Decision points: if, elif, for, while, and, or, try/except
```

| Score | Interpretation |
|---|---|
| 1–5 | Simple, low risk ✅ |
| 6–10 | Moderate, acceptable 🟡 |
| 11+ | Complex, needs refactoring 🔴 |

### Code Duplication Ratio

Measures how much of the codebase is repeated. Duplicated code doubles the maintenance effort for every change.

```
Code Duplication Ratio = (Duplicate lines / Total lines) × 100%

Rules: 3+ consecutive similar lines = duplication. Ignore blank lines and comments.
```

| Score | Interpretation |
|---|---|
| 0–5% | Excellent ✅ |
| 5–10% | Needs attention 🟡 |
| 10%+ | High technical debt 🔴 |

---

## ✅ Your Tasks

### 🔍 Task 1 — Calculate Cyclomatic Complexity

Open `shopping_cart.py` and calculate the Cyclomatic Complexity for each function.

**Instructions:**
1. Count all decision points in the function (`if`, `elif`, `for`, `while`, `and`, `or`)
2. Add 1 to get the Cyclomatic Complexity
3. Fill in the table below

**Example:**
```python
def example(x):
    if x > 0 and x < 10:  # 2 decision points: if, and
        return "small"
    elif x >= 10:          # 1 decision point: elif
        return "large"

# Cyclomatic Complexity = 3 + 1 = 4
```

**Fill in this table:**

| Function | Decision Points | Cyclomatic Complexity | Risk Level |
|---|---|---|---|
| `calculate_item_price` | | | |
| `calculate_shipping` | | | |
| `calculate_total_with_tax` | | | |
| **Average** | | | |

**Questions:**
- 🤔 Which function is the most complex?
- 🤔 Are any functions above the threshold of 10?

---

### 🔎 Task 2 — Calculate Code Duplication

Inspect `shopping_cart.py` for repeated code patterns (3 or more consecutive similar lines).

> 💡 **Hint:** Look carefully at `calculate_item_price` and `calculate_total_with_tax` — do they share any logic?

**Fill in this analysis:**

```
Duplicate Block:
  Lines:                 _________________________________
  Appears in:            _________________________________
  Number of instances:   ____
  Lines per instance:    ____
  Total duplicate lines: ____

Total lines of code:     ____
Total duplicate lines:   ____
Duplication Ratio:       ____ %
```

**Questions:**
- 🤔 What exact code is duplicated?
- 🤔 How many times does it appear?
- 🤔 How would you eliminate the duplication?

---

### 📋 Task 3 — Refactoring Plan

Based on your analysis from Tasks 1 and 2, summarise your findings and propose a refactoring recommendation.

**Summary:**

- Average Complexity: _______
- Duplication Ratio: _______ %
- Technical Debt Level: *(Low / Medium / High)*

**Refactoring Recommendation:**

Write 2–3 sentences explaining:
- What should be refactored?
- Why is it a problem?
- How would you fix it?

---

## 📦 Deliverable

A completed analysis containing the filled complexity table, the duplication calculation, and a written refactoring recommendation supported by your metrics.

---

## 🔵 Optional Extension

Implement the refactoring you proposed in Task 3. Apply the **DRY principle** (Don't Repeat Yourself) by eliminating the duplicate logic and verify that your changes reduce the duplication ratio to 0% without increasing complexity.

---

> 🚀 *You cannot manage what you cannot measure. Metrics make technical debt visible — and visible debt can be fixed.*
