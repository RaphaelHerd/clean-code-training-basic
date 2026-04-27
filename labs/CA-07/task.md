# 🧪 Lab CA-07 — Separation of Concerns: Refactoring Legacy Code

> 👤 **Individual Exercise** &nbsp;|&nbsp; 🗂️ Topic: Design Principles · Separation of Concerns &nbsp;|&nbsp; 📐 Artifacts: `product_catalog.py` · `price_engine.py` · `receipt_printer.py` · `basket.py`

---

## 📖 Context

Before the ShopFast project was started, ALDI's checkout logic lived in a single Python script. It was written quickly to meet a deadline and has never been refactored. It works — but every change is risky because every concern is tangled together.

The **Separation of Concerns** principle says: break your code into small pieces, each of which fulfils exactly one clearly defined task. A module that does one thing has exactly one reason to change. A module that does five things has five.

In this lab you work on the provided legacy file `checkout_legacy.py`. Copy it from this lab's directory into a new working folder (`lab_c01/`) and refactor it into focused modules. After you are done, compare what you built with the ShopFast architecture from Labs CA-01 to CA-06 — you will find the same separation, arrived at from the opposite direction.

---

## ✅ Your Tasks

### 🔍 Step 1 — Identify the Concerns

Open `checkout_legacy.py` and read it carefully. The file mixes at least five distinct concerns in a single function. Identify each one and write it down before touching any code.

Use this table as your worksheet:

| Concern | Lines in legacy file | Single reason to change |
|---|---|---|
| Product lookup | ? | Product data moves to a database |
| Basket & line-price calculation | ? | Pricing rules change |
| Discount logic | ? | Promotion rules change |
| Tax calculation | ? | VAT rate changes |
| Receipt formatting & output | ? | Output format or channel changes |

> 💡 **Tip:** If you cannot name a single, concrete reason why a block of code would change independently of the others, it might belong in an adjacent concern. Good separation makes change reasons obvious.

---

### 🏪 Step 2 — Extract `product_catalog.py`

Create `product_catalog.py`. Move the `PRODUCTS` list and the product-lookup logic here. Expose a single function `find_product(product_id: str)` that returns the product dict or raises `ValueError`.

```python
# product_catalog.py
from decimal import Decimal

PRODUCTS = [...]  # move from checkout_legacy.py


def find_product(product_id: str) -> dict:
    product = next((p for p in PRODUCTS if p["id"] == product_id), None)
    if product is None:
        raise ValueError(f"Product '{product_id}' not found")
    return product
```

---

### 💰 Step 3 — Extract `price_engine.py`

Create `price_engine.py`. Move all price calculation logic here: line price, bulk discount, loyalty discount, and VAT. Expose two functions: `calculate_line_price` and `calculate_totals`.

```python
# price_engine.py
from decimal import Decimal

BULK_THRESHOLD = 3
BULK_DISCOUNT_RATE = Decimal("0.10")
LOYALTY_DISCOUNT_RATE = Decimal("0.05")
VAT_RATE = Decimal("0.19")


def calculate_line_price(unit_price: Decimal, quantity: int) -> tuple[Decimal, bool]:
    """Returns (line_price, bulk_discount_applied)."""
    ...


def calculate_totals(subtotal: Decimal) -> tuple[Decimal, Decimal, Decimal]:
    """Returns (loyalty_discount, tax, total)."""
    ...
```

---

### 🧾 Step 4 — Extract `receipt_printer.py`

Create `receipt_printer.py`. Move all `print()` calls and string formatting here. This module is the only one allowed to write to the console.

```python
# receipt_printer.py
from decimal import Decimal


def print_receipt(receipt_lines: list[str], subtotal: Decimal,
                  loyalty_discount: Decimal, tax: Decimal, total: Decimal) -> None:
    ...
```

---

### 🛒 Step 5 — Simplify the Coordinator

Rewrite `checkout_legacy.py` (or rename it `checkout.py`) so that `process_checkout` is now a thin coordinator: it calls `find_product`, `calculate_line_price`, `calculate_totals`, and `print_receipt`. It contains no business logic of its own.

The function should now read like a summary of what happens, not like the implementation of how it happens.

> 💡 **Tip:** A well-separated function reads almost like English: "find the product, calculate the price, accumulate the subtotal, print the receipt." If you need to read the code line by line to understand what it does, the abstraction is not yet complete.

---

### 🔎 Step 6 — Compare with ShopFast

Lay the four modules you just created next to the ShopFast architecture from CA-01 to CA-06.

| Legacy module | ShopFast equivalent |
|---|---|
| `product_catalog.py` | `infrastructure/in_memory_product_repository.py` + `entities/product.py` |
| `price_engine.py` | `use_cases/checkout_use_case.py` |
| `receipt_printer.py` | `gateways/basket_presenter.py` |
| `checkout.py` (coordinator) | `gateways/basket_controller.py` |

The concerns are identical — what ShopFast adds is **enforced layer boundaries and dependency direction**. You separated the concerns by instinct; Clean Architecture formalises the rules.

---

## 📦 Deliverable

1. 📄 `product_catalog.py` — product data and `find_product` lookup function
2. 📄 `price_engine.py` — `calculate_line_price` and `calculate_totals` functions
3. 📄 `receipt_printer.py` — `print_receipt` function, the only module that calls `print()`
4. 📄 `checkout.py` — thin coordinator with no business logic
5. ✅ Running `python checkout.py` produces the same output as the original `checkout_legacy.py`

---

> 🧩 *Separation of Concerns is the first and most fundamental design principle. Everything else — SOLID, Clean Architecture, design patterns — is built on top of it.*
