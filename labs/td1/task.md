# Lab: Measuring Technical Debt with Manual Metrics

## Learning Objectives
By the end of this lab, you will be able to:
1. Calculate Cyclomatic Complexity manually
2. Calculate Code Duplication Ratio manually
3. Understand what these metrics tell us about technical debt
4. Propose simple refactoring solutions

## Metric 1: Cyclomatic Complexity

### What is it?
Cyclomatic Complexity measures the number of independent paths through code. Higher complexity = harder to understand, test, and maintain.

### Formula
```
Cyclomatic Complexity = Number of decision points + 1

Decision points include:
- if, elif
- for, while
- and, or (in conditions)
- try/except
```

### Interpretation
- **1-5**: Simple, low risk ✅
- **6-10**: Moderate, acceptable 🟡
- **11+**: Complex, needs refactoring 🔴

## Metric 2: Code Duplication Ratio

### What is it?
Code Duplication measures how much code is repeated. Duplicated code = higher maintenance cost.

### Formula
```
Code Duplication Ratio = (Duplicate lines / Total lines) × 100%

Rules:
- 3+ consecutive similar lines = duplication
- Count each instance
- Ignore blank lines and comments
```

### Interpretation
- **0-5%**: Excellent ✅
- **5-10%**: Needs attention 🟡
- **10%+**: High technical debt 🔴

## Your Tasks

### Task 1: Calculate Cyclomatic Complexity (10 minutes)

Analyze `shopping_cart.py` and calculate complexity for each function.

**Instructions:**
1. Count decision points (if, elif, for, while, and, or)
2. Add 1 to get Cyclomatic Complexity
3. Fill in the table

**Example:**
```python
def example(x):
    if x > 0 and x < 10:  # 2 decision points: if, and
        return "small"
    elif x >= 10:          # 1 decision point: elif
        return "large"

Cyclomatic Complexity = 3 + 1 = 4
```

**Fill in this table:**

| Function Name | Decision Points | Cyclomatic Complexity | Risk Level |
|---------------|-----------------|----------------------|------------|
| `calculate_item_price` | | | |
| `calculate_shipping` | | | |
| `calculate_total_with_tax` | | | |
| **AVERAGE** | | | |

**Questions:**
1. Which function is most complex?
2. Are any functions too complex (>10)?

### Task 2: Calculate Code Duplication

Find duplicated code in `shopping_cart.py`.

**Instructions:**
1. Look for repeated code patterns (3+ lines)
2. Count duplicate lines
3. Calculate duplication ratio

**Hint:** Look carefully at `calculate_item_price` and `calculate_total_with_tax` - do they share any code?

**Fill in this analysis:**

```
Duplicate Block:
Lines: _________________________________
Appears in: ____________________________
Instances: ____
Lines per instance: ____
Total duplicate lines: ____

Total lines of code: _______
Total duplicate lines: _______
Duplication Ratio: _______ %
```

**Questions:**
1. What code is duplicated?
2. How many times does it appear?
3. How would you fix it?


### Task 3: Refactoring Plan 

- Average Complexity: _______
- Duplication Ratio: _______%
- Technical Debt Level: (Low / Medium / High)

**Refactoring Recommendation:**

Write 2-3 sentences explaining:
- What should be refactored?
- Why is it a problem?
- How would you fix it?