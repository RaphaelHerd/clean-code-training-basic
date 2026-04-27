# ✅ Solution — Lab TD-01: Measuring Technical Debt with Manual Metrics

---

## Task 1 — Cyclomatic Complexity

### `calculate_item_price`

```python
def calculate_item_price(base_price, quantity, item_type):
    total = base_price * quantity
    if item_type == "book":           # 1: if
        total = total * 0.9
    elif item_type == "electronics":  # 2: elif
        total = total * 0.95
    return total
```

**Decision points:** 2 &nbsp;|&nbsp; **Complexity:** 3 &nbsp;|&nbsp; **Risk:** ✅ Low

---

### `calculate_shipping`

```python
def calculate_shipping(total_price):
    if total_price >= 100:    # 1: if
        return 0
    elif total_price >= 50:   # 2: elif
        return 5.99
    else:
        return 9.99
```

**Decision points:** 2 &nbsp;|&nbsp; **Complexity:** 3 &nbsp;|&nbsp; **Risk:** ✅ Low

---

### `calculate_total_with_tax`

```python
def calculate_total_with_tax(base_price, quantity, item_type):
    total = base_price * quantity
    if item_type == "book":           # 1: if
        total = total * 0.9
    elif item_type == "electronics":  # 2: elif
        total = total * 0.95
    tax = total * 0.19
    return total + tax
```

**Decision points:** 2 &nbsp;|&nbsp; **Complexity:** 3 &nbsp;|&nbsp; **Risk:** ✅ Low

---

### Summary Table

| Function | Decision Points | Cyclomatic Complexity | Risk Level |
|---|---|---|---|
| `calculate_item_price` | 2 | 3 | Low ✅ |
| `calculate_shipping` | 2 | 3 | Low ✅ |
| `calculate_total_with_tax` | 2 | 3 | Low ✅ |
| **Average** | **2.0** | **3.0** | **Low ✅** |

**Answers:**
1. All three functions share the same complexity — none is more complex than the others.
2. No function exceeds the threshold of 10. Complexity alone does not reveal a problem here.

---

## Task 2 — Code Duplication

### Duplicate Block Found: Discount Calculation Logic

```python
total = base_price * quantity

if item_type == "book":
    total = total * 0.9
elif item_type == "electronics":
    total = total * 0.95
```

| | |
|---|---|
| Appears in | `calculate_item_price` and `calculate_total_with_tax` |
| Lines per instance | 5 |
| Number of instances | 2 |
| Total duplicate lines | 10 |
| Total lines of code | 21 *(excluding blank lines, comments, def/return)* |
| **Duplication Ratio** | **(10 / 21) × 100% = 47.6% 🔴** |

**Status: CRITICAL — well above the 10% threshold.**

**Answers:**
1. The discount calculation logic (`price × quantity` + item type discount) is duplicated.
2. It appears twice: once in `calculate_item_price`, once in `calculate_total_with_tax`.
3. Make `calculate_total_with_tax` call `calculate_item_price` instead of repeating the logic.

---

## Task 3 — Refactoring Plan

**Summary:**
- Average Complexity: **3.0** ✅
- Duplication Ratio: **47.6%** 🔴
- Technical Debt Level: **High** (driven entirely by duplication)

**Key insight:** Low complexity does not mean low technical debt. Both metrics are needed — this code scores well on complexity but fails badly on duplication.

**Refactoring Recommendation:**

The discount logic in `calculate_total_with_tax` is a copy of `calculate_item_price`. Any change to discount rates or addition of a new item type must currently be applied in two places, which doubles the risk of inconsistency. The fix is straightforward: remove the duplication by having `calculate_total_with_tax` delegate to `calculate_item_price`.

---

## Optional Extension — Refactored Code

```python
"""
Shopping Cart - Refactored (DRY)
"""

def calculate_item_price(base_price, quantity, item_type):
    """Calculate price for a single item with discounts."""
    total = base_price * quantity
    if item_type == "book":
        total = total * 0.9
    elif item_type == "electronics":
        total = total * 0.95
    return total


def calculate_shipping(total_price):
    """Calculate shipping cost based on order total."""
    if total_price >= 100:
        return 0
    elif total_price >= 50:
        return 5.99
    else:
        return 9.99


def calculate_total_with_tax(base_price, quantity, item_type):
    """Calculate final price including tax."""
    item_price = calculate_item_price(base_price, quantity, item_type)
    tax = item_price * 0.19
    return item_price + tax
```

**Metrics after refactoring:**

| Metric | Before | After |
|---|---|---|
| Average Complexity | 3.0 ✅ | 3.0 ✅ |
| Duplication Ratio | 47.6% 🔴 | 0% ✅ |
| Technical Debt Level | High | Low |

A five-minute change eliminated all duplication with no increase in complexity.
