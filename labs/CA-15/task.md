# 🧪 Lab CA-15 — Strategy: Pluggable Pricing Engine

> 👤 **Individual Exercise** &nbsp;|&nbsp; 🗂️ Topic: Design Patterns · Strategy &nbsp;|&nbsp; 📐 Artifacts: `use_cases/pricing_strategies.py` · updated `use_cases/pricing_service.py` · updated `main.py`

---

## 📖 Context

`PricingService` calculates the total as `subtotal − discount + VAT`. This works for the default case, but ALDI runs different pricing modes depending on context: standard prices, weekly promotional prices, and internal employee prices. The rates and rules differ for each.

Currently, the only way to change pricing behaviour is to modify `PricingService` — violating OCP again. The **Strategy** pattern solves this: extract the variable part (the unit price calculation per item) into interchangeable strategy objects. `PricingService` holds a reference to the active strategy and delegates to it. Swapping strategies requires changing one line in `main.py`.

This lab builds directly on `PricingService` and `IPricingService` from previous labs.

---

## ✅ Your Tasks

### 🧮 Step 1 — Define the `PricingStrategy` Protocol

Create `use_cases/pricing_strategies.py`. Define a `PricingStrategy` Protocol — a single method that takes a basket item and returns its effective unit price.

```python
from typing import Protocol
from decimal import Decimal
from entities.basket import BasketItem


class PricingStrategy(Protocol):
    def get_unit_price(self, item: BasketItem) -> Decimal: ...
```

---

### 💶 Step 2 — Write Three Strategy Implementations

Add three concrete strategies to `use_cases/pricing_strategies.py`:

**`StandardPricingStrategy`** — returns the catalogue unit price unchanged.

```python
class StandardPricingStrategy:
    def get_unit_price(self, item: BasketItem) -> Decimal:
        return item.product.unit_price
```

**`ALDIWeeklySpecialStrategy`** — applies a 15% discount to all items in the `"Bakery"` or `"Dairy"` categories.

```python
class ALDIWeeklySpecialStrategy:
    DISCOUNTED_CATEGORIES = {"Bakery", "Dairy"}
    DISCOUNT_RATE = Decimal("0.15")

    def get_unit_price(self, item: BasketItem) -> Decimal:
        if item.product.category in self.DISCOUNTED_CATEGORIES:
            return item.product.unit_price * (1 - self.DISCOUNT_RATE)
        return item.product.unit_price
```

**`EmployeeDiscountStrategy`** — applies a flat 20% discount to every item.

```python
class EmployeeDiscountStrategy:
    DISCOUNT_RATE = Decimal("0.20")

    def get_unit_price(self, item: BasketItem) -> Decimal:
        return item.product.unit_price * (1 - self.DISCOUNT_RATE)
```

> 💡 **Tip:** The strategies only decide the **unit price** — not the total, not the VAT, not the discount label. `PricingService` still handles the higher-level assembly. Each class does one thing.

---

### ✏️ Step 3 — Update `PricingService`

Open `use_cases/pricing_service.py`. Add a `PricingStrategy` constructor parameter. Replace the direct `item.product.unit_price` calls with `self._strategy.get_unit_price(item)`.

```python
from decimal import Decimal

from entities.basket import BasketItem
from use_cases.discount_policy import DiscountPolicy
from use_cases.pricing_models import PricingBreakdown
from use_cases.pricing_strategies import PricingStrategy


class PricingService:
    TAX_RATE = Decimal("0.19")

    def __init__(self, strategy: PricingStrategy) -> None:
        self._strategy = strategy

    def calculate_breakdown(
        self,
        items: list[BasketItem],
        discount_policy: DiscountPolicy,
    ) -> PricingBreakdown:
        subtotal = sum(
            (self._strategy.get_unit_price(item) * item.quantity for item in items),
            Decimal("0"),
        )
        discount = discount_policy.calculate_discount(subtotal)
        after_discount = subtotal - discount
        tax = after_discount * self.TAX_RATE
        total = after_discount + tax
        return PricingBreakdown(
            subtotal=subtotal,
            discount=discount,
            tax=tax,
            total=total,
        )

    def calculate_total(
        self,
        items: list[BasketItem],
        discount_policy: DiscountPolicy,
    ) -> Decimal:
        return self.calculate_breakdown(items, discount_policy).total
```

---

### 🔌 Step 4 — Demonstrate Strategy Swapping in `main.py`

Open `main.py`. Instantiate a strategy and inject it into `PricingService`. Run the application twice: once with `StandardPricingStrategy` and once with `ALDIWeeklySpecialStrategy`. Observe the receipt total change for items in the `"Bakery"` and `"Dairy"` categories.

```python
from use_cases.pricing_strategies import StandardPricingStrategy, ALDIWeeklySpecialStrategy

# Standard pricing:
pricing_service = PricingService(StandardPricingStrategy())

# Weekly special — swap this one line, nothing else changes:
# pricing_service = PricingService(ALDIWeeklySpecialStrategy())
```

Confirm that `CheckoutUseCase`, `BasketController`, and `BasketPresenter` required no changes.

---

### 🔍 Step 5 — Verify the Blast Radius

Open every file changed in this lab and count the files that needed modification. Only three should appear:

| File | Change |
|---|---|
| `use_cases/pricing_strategies.py` | **new file** — three strategy classes |
| `use_cases/pricing_service.py` | accepts strategy via constructor; delegates `get_unit_price` |
| `main.py` | injects chosen strategy into `PricingService` |

All use cases, controllers, presenters, repositories, and observers remain untouched. This is the Strategy pattern's promise: **the algorithm varies independently from the clients that use it**.

---

## 📦 Deliverable

1. 📄 `use_cases/pricing_strategies.py` — `PricingStrategy` Protocol plus `StandardPricingStrategy`, `ALDIWeeklySpecialStrategy`, `EmployeeDiscountStrategy`
2. 📄 `use_cases/pricing_service.py` — accepts `PricingStrategy` via constructor; uses `strategy.get_unit_price` per item
3. 📄 `main.py` — active strategy injected into `PricingService`; swap demonstrated
4. ✅ Swapping from `StandardPricingStrategy` to `ALDIWeeklySpecialStrategy` changes the receipt total without modifying any use case, controller, or presenter

---

> 🔀 *The Strategy pattern externalises the variable part of an algorithm. The context (PricingService) stays stable; the strategies are free to multiply without touching it.*
