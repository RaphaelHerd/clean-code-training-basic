# 🧪 Lab CA-08 — SOLID: Fix the Pricing Module

> 👤 **Individual Exercise** &nbsp;|&nbsp; 🗂️ Topic: Design Principles · SOLID &nbsp;|&nbsp; 📐 Artifacts: `use_cases/pricing_service.py` · `use_cases/discount_policy.py` · `use_cases/pricing_interfaces.py` · `gateways/pricing_presenter.py`

---

## 📖 Context

After the ShopFast clean architecture was set up, a team member added a pricing module to implement discounts and VAT. The code works — but it violates four of the five SOLID principles in a single file.

SOLID is a collection of five principles for structured, maintainable object-oriented design. Each violation makes the code harder to change in a predictable way. Fixing them now protects every developer who extends this module in the future.

Copy `pricing_module_v1.py` from this lab directory into your ShopFast project and study it before writing any code. The violations are documented inline with comments.

> 💡 **Tip:** Read the violation markers in order — SRP → OCP → ISP → DIP. Each fix builds a cleaner foundation for the next one.

---

## ✅ Your Tasks

### 1️⃣ Step 1 — Fix SRP: Split Calculation from Formatting

`PricingService.calculate_total` does two things: it computes a price **and** it prints the result. These are two reasons to change the class. Extract the formatting into a separate class in the gateways layer.

Create `gateways/pricing_presenter.py`:

```python
from decimal import Decimal


class PricingPresenter:

    def format_summary(
        self,
        subtotal: Decimal,
        discount: Decimal,
        tax: Decimal,
        total: Decimal,
    ) -> str:
        lines = [
            f"  Subtotal:  €{subtotal:.2f}",
            f"  Discount:  -€{discount:.2f}",
            f"  VAT:       €{tax:.2f}",
            f"  Total:     €{total:.2f}",
        ]
        return "\n".join(lines)
```

Then remove all `print()` calls and formatting from `PricingService`. The service must return values — it must never print them.

---

### 2️⃣ Step 2 — Fix OCP: Introduce a `DiscountPolicy` ABC

The `if/elif` chain for discount codes forces you to edit `calculate_total` every time a new promotion is added. Replace it with an abstract `DiscountPolicy` that each promotion type implements.

Create `use_cases/discount_policy.py`:

```python
from abc import ABC, abstractmethod
from decimal import Decimal


class DiscountPolicy(ABC):

    @abstractmethod
    def calculate_discount(self, subtotal: Decimal) -> Decimal: ...


class NoDiscount(DiscountPolicy):
    def calculate_discount(self, subtotal: Decimal) -> Decimal:
        return Decimal("0")


class PercentageDiscount(DiscountPolicy):
    def __init__(self, rate: Decimal) -> None:
        self._rate = rate

    def calculate_discount(self, subtotal: Decimal) -> Decimal:
        return subtotal * self._rate


class StaffDiscount(DiscountPolicy):
    RATE = Decimal("0.15")

    def calculate_discount(self, subtotal: Decimal) -> Decimal:
        return subtotal * self.RATE
```

Update `PricingService.calculate_total` to accept a `DiscountPolicy` parameter. Adding `BlackFridayDiscount` in the future requires only a new class — not a change to `PricingService`.

---

### 3️⃣ Step 3 — Fix ISP: Split the Fat Interface

`IBasketOperations` forces every implementor to define eight methods, including `generate_receipt` and `persist_basket` which belong in different layers entirely. Split it into three focused interfaces.

Create `use_cases/pricing_interfaces.py` and add:

```python
from abc import ABC, abstractmethod


class IBasketMutations(ABC):
    @abstractmethod
    def add_item(self, basket, product, quantity): ...

    @abstractmethod
    def remove_item(self, basket, product_id): ...

    @abstractmethod
    def clear(self, basket): ...


class IBasketPricing(ABC):
    @abstractmethod
    def calculate_total(self, basket): ...

    @abstractmethod
    def apply_discount(self, basket, policy): ...
```

Remove `generate_receipt` and `persist_basket` from all interfaces — they do not belong at this level.

---

### 4️⃣ Step 4 — Fix DIP: Create `IPricingService` and Clean Up `CheckoutUseCase`

`CheckoutUseCaseV1` creates a `PricingService()` internally. Add an abstract interface to `use_cases/pricing_interfaces.py` so `CheckoutUseCase` depends on an abstraction:

```python
from typing import Protocol
from decimal import Decimal


class IPricingService(Protocol):
    def calculate_total(self, items, discount_policy) -> Decimal: ...
```

Create `use_cases/pricing_service.py` with the clean `PricingService` that results from your SRP and OCP fixes. It should accept a `DiscountPolicy` in `calculate_total` and return a `Decimal` without printing anything.

> 💡 **Tip:** `Protocol` (from `typing`) is Python's structural typing mechanism — a class satisfies a Protocol if it has the right methods, without needing to inherit from it. This is more flexible than ABC for dependency inversion at layer boundaries.

---

## 📦 Deliverable

1. 📄 `use_cases/discount_policy.py` — `DiscountPolicy` ABC with `NoDiscount`, `PercentageDiscount`, `StaffDiscount`
2. 📄 `use_cases/pricing_interfaces.py` — `IBasketMutations`, `IBasketPricing`, `IPricingService` Protocol
3. 📄 `use_cases/pricing_service.py` — clean `PricingService` with no `print()` calls, accepting a `DiscountPolicy`
4. 📄 `gateways/pricing_presenter.py` — `PricingPresenter.format_summary` for display formatting
5. ✅ `PricingService.calculate_total` contains no `if/elif` discount chain and no `print()` calls

---

> 🏗️ *Each SOLID fix narrows the blast radius of a future change. After this lab, a new promotion type is a new file — not a search-and-replace across the codebase.*
