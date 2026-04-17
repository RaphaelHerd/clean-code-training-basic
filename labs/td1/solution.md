# Solution: Measuring Technical Debt with Manual Metrics

## Task 1: Cyclomatic Complexity Analysis

### Function 1: `calculate_item_price`

```python
def calculate_item_price(base_price, quantity, item_type):
    total = base_price * quantity

    if item_type == "book":        # 1: if
        total = total * 0.9
    elif item_type == "electronics":  # 2: elif
        total = total * 0.95

    return total
```

**Decision Points:** 2 (if + elif)
**Cyclomatic Complexity:** 2 + 1 = **3**
**Risk Level:** ✅ Low (simple)

---

### Function 2: `calculate_shipping`

```python
def calculate_shipping(total_price):
    if total_price >= 100:    # 1: if
        return 0
    elif total_price >= 50:   # 2: elif
        return 5.99
    else:
        return 9.99
```

**Decision Points:** 2 (if + elif)
**Cyclomatic Complexity:** 2 + 1 = **3**
**Risk Level:** ✅ Low (simple)

---

### Function 3: `calculate_total_with_tax`

```python
def calculate_total_with_tax(base_price, quantity, item_type):
    total = base_price * quantity

    if item_type == "book":        # 1: if
        total = total * 0.9
    elif item_type == "electronics":  # 2: elif
        total = total * 0.95

    tax = total * 0.19
    return total + tax
```

**Decision Points:** 2 (if + elif)
**Cyclomatic Complexity:** 2 + 1 = **3**
**Risk Level:** ✅ Low (simple)

---

### Summary Table

| Function Name | Decision Points | Cyclomatic Complexity | Risk Level |
|---------------|-----------------|----------------------|------------|
| `calculate_item_price` | 2 | 3 | Low ✅ |
| `calculate_shipping` | 2 | 3 | Low ✅ |
| `calculate_total_with_tax` | 2 | 3 | Low ✅ |
| **AVERAGE** | **2.0** | **3.0** | **Low ✅** |

### Answers

1. **Which function is most complex?**
   - All three functions have the same complexity (3)
   - All are simple and easy to understand

2. **Are any functions too complex (>10)?**
   - No, all functions are well below the threshold
   - Average complexity of 3 is excellent

---

## Task 2: Code Duplication Analysis

### Duplicate Block: Discount Calculation

**Pattern Found:**
```python
total = base_price * quantity

if item_type == "book":
    total = total * 0.9
elif item_type == "electronics":
    total = total * 0.95
```

**Analysis:**
- **Appears in:** `calculate_item_price` and `calculate_total_with_tax`
- **Lines per instance:** 5 lines
- **Number of instances:** 2
- **Total duplicate lines:** 5 × 2 = **10 lines**

---

### Calculation

```
Total lines of code: 21 lines
(excluding blank lines, comments, and def/return statements)

Duplicate lines: 10 lines

Code Duplication Ratio = (10 / 21) × 100% = 47.6%
```

**Status:** 🔴 **CRITICAL - Very High Technical Debt!**

This is extremely high duplication (threshold is 10%).

---

### Answers

1. **What code is duplicated?**
   - The discount calculation logic (base_price × quantity with item type discounts)

2. **How many times does it appear?**
   - 2 times (in `calculate_item_price` and `calculate_total_with_tax`)

3. **How would you fix it?**
   - Extract the discount logic into a reusable function
   - Make `calculate_total_with_tax` call `calculate_item_price`

---

## Task 3: Refactoring Plan

### Current Metrics

- **Average Complexity:** 3.0 ✅ (Excellent)
- **Duplication Ratio:** 47.6% 🔴 (Critical)
- **Technical Debt Level:** **HIGH** (due to duplication)

---

### Problem Analysis

**What should be refactored?**
The discount calculation logic is duplicated between `calculate_item_price` and `calculate_total_with_tax`. This means any change to discount rates or adding new item types requires editing multiple functions.

**Why is it a problem?**
- **Maintenance Risk:** If we add a new item type (e.g., "clothing" with 15% discount), we must remember to update both functions
- **Bug Risk:** The two functions could get out of sync if someone updates one but forgets the other
- **Wasted Effort:** Any change requires 2× the work

**How would you fix it?**
Use the DRY principle (Don't Repeat Yourself). Make `calculate_total_with_tax` reuse `calculate_item_price` instead of duplicating its logic.

---

### Refactored Code

```python
"""
Shopping Cart - Refactored Version (No Duplication)
"""

def calculate_item_price(base_price, quantity, item_type):
    """Calculate price for a single item with discounts"""
    total = base_price * quantity

    if item_type == "book":
        total = total * 0.9  # 10% discount
    elif item_type == "electronics":
        total = total * 0.95  # 5% discount

    return total


def calculate_shipping(total_price):
    """Calculate shipping cost based on order total"""
    if total_price >= 100:
        return 0
    elif total_price >= 50:
        return 5.99
    else:
        return 9.99


def calculate_total_with_tax(base_price, quantity, item_type):
    """Calculate final price including tax - REFACTORED VERSION"""
    # Reuse the existing function instead of duplicating logic!
    item_price = calculate_item_price(base_price, quantity, item_type)
    tax = item_price * 0.19  # 19% VAT
    return item_price + tax
```

---

### Impact of Refactoring

**New Metrics:**
- **Complexity:** Still 3.0 ✅ (unchanged - good!)
- **Duplication Ratio:** 0% ✅ (down from 47.6%!)
- **Technical Debt:** **LOW** ✅

**Cost to Refactor:**
- **Time:** ~5 minutes
- **Risk:** Very low (simple change)

## Key Insights

### What These Metrics Teach Us

1. **Low Complexity ≠ No Technical Debt**
   - All functions have low complexity (3)
   - But duplication ratio is critical (47.6%)
   - Both metrics are important!

2. **Duplication is Expensive**
   - Currently: change discount logic = edit 2 places
   - After refactoring: edit 1 place
   - **50% reduction in maintenance effort**

3. **Simple Fixes, Big Impact**
   - 5-minute refactoring
   - Eliminates 47.6% duplication
   - Prevents future bugs