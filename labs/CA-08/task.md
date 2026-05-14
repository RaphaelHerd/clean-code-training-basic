# 🧪 Lab CA-08 — SOLID: Fix the Pricing Module

> 👤 **Individual Exercise** &nbsp;|&nbsp; 🗂️ Topic: Design Principles · SOLID &nbsp;|&nbsp; 📐 Artifacts: `use_cases/pricing_module_v1.py` · `use_cases/pricing_service.py` · `use_cases/discount_policy.py` · `use_cases/pricing_models.py` · `use_cases/pricing_interfaces.py` · `gateways/pricing_presenter.py`

---

## 📖 Context

After the ShopFast clean architecture was set up, a team member added a pricing module to implement discounts and VAT. The code **works** — but it violates four of the five SOLID principles.

Your job has two phases:

1. **Integrate** the bad module into the running ShopFast application so you can see it work.
2. **Refactor** it step by step, fixing one SOLID violation at a time.

Do not skip phase 1. Seeing broken-but-working code first makes the violations concrete, and gives you a runnable baseline you can compare against after each refactoring step.

> 💡 **Tip:** Read the violation markers in order — SRP → OCP → ISP → DIP. Each fix builds a cleaner foundation for the next one.

---

## 🔌 Step 0 — Integrate First, Refactor Second

### 0a — Copy the starter file

Copy `pricing_module_v1.py` from this lab directory into your project's `use_cases/` folder:

```
use_cases/
└── pricing_module_v1.py   ← copy here
```

Open the file and read every violation comment before continuing.

---

### 0b — Add `discount_code` to `CheckoutRequest`

Open `use_cases/dto.py`. Add one field to `CheckoutRequest`:

```python
@dataclass
class CheckoutRequest:
    basket_id: str
    discount_code: str = ""   # ← add this line
```

This field lets the caller pass a discount code all the way through to the pricing service.

---

### 0c — Wire `PricingService` into `CheckoutUseCase`

Open `use_cases/checkout_use_case.py` and import the starter service:

```python
from use_cases.pricing_module_v1 import PricingService
```

Then instantiate it inside the constructor:

```python
class CheckoutUseCase:

    def __init__(self, basket_repository: BasketRepository) -> None:
        self._basket_repo = basket_repository
        self._pricing = PricingService()   # ← DIP violation: concrete dependency
```

Finally, use it inside `execute()`:

```python
total = self._pricing.calculate_total(
    basket.items,
    request.discount_code,
)
```

Keep the rest of the response construction as it was:

```python
return CheckoutResponse(
    basket_id=basket.id,
    item_count=len(basket.items),
    total_price=total,
    receipt_lines=[
        f"{item.product.name} x{item.quantity}  €{item.subtotal:.2f}"
        for item in basket.items
    ],
)
```

---

### 0d — Pass a discount code in `main.py`

Find the line in `main.py` where you call checkout and add a discount code:

```python
from use_cases.dto import CheckoutRequest

checkout_use_case.execute(
    CheckoutRequest(basket_id="basket-1", discount_code="PERCENT10")
)
```

---

### 0e — Run and verify

```
python main.py
```

Expected behavior: checkout still succeeds, and the pricing service prints a debug line similar to:

```text
[PRICING DEBUG] Subtotal: €5.56 | Discount: -€0.56 | Tax: €0.95 → Total: €5.95
```

The system is using the bad pricing module. **Commit this state** — you will refactor from here.

---

## ✅ Your Tasks

### 1️⃣ Step 1 — Fix SRP: Split Calculation from Formatting

`PricingService` should calculate prices. It should not print, format currency, or decide how a pricing summary looks.

Create `use_cases/pricing_models.py` with the pricing value object:

```python
from dataclasses import dataclass
from decimal import Decimal

@dataclass(frozen=True)
class PricingBreakdown:
    subtotal: Decimal
    discount: Decimal
    tax: Decimal
    total: Decimal
```

Then create `use_cases/pricing_service.py`:

```python
from decimal import Decimal
from entities.basket import BasketItem
from use_cases.pricing_models import PricingBreakdown

class PricingService:
    TAX_RATE = Decimal("0.19")

    def calculate_breakdown(
        self,
        items: list[BasketItem],
        discount_code: str = "",
    ) -> PricingBreakdown:
        subtotal = sum((item.product.unit_price * item.quantity for item in items), Decimal("0"))

        if discount_code == "PERCENT10":
            discount = subtotal * Decimal("0.10")
        elif discount_code == "PERCENT20":
            discount = subtotal * Decimal("0.20")
        elif discount_code == "STAFF":
            discount = subtotal * Decimal("0.15")
        else:
            discount = Decimal("0")

        after_discount = subtotal - discount
        tax = after_discount * self.TAX_RATE
        total = after_discount + tax
        return PricingBreakdown(subtotal, discount, tax, total)

    def calculate_total(self, items: list[BasketItem], discount_code: str = "") -> Decimal:
        return self.calculate_breakdown(items, discount_code).total
```

Then create `gateways/pricing_presenter.py`:

```python
from use_cases.pricing_models import PricingBreakdown

class PricingPresenter:

    def format_summary(self, breakdown: PricingBreakdown) -> str:
        lines = [
            f"  Subtotal:  €{breakdown.subtotal:.2f}",
            f"  Discount:  -€{breakdown.discount:.2f}",
            f"  VAT:       €{breakdown.tax:.2f}",
            f"  Total:     €{breakdown.total:.2f}",
        ]
        return "\n".join(lines)
```

`PricingService` now has no `print()` calls. The pricing breakdown still exists, but formatting has moved to the gateway layer.

---

### 2️⃣ Step 2 — Fix OCP: Introduce `DiscountPolicy`

The `if/elif` chain still violates OCP. Adding a new discount requires editing `PricingService`. Replace discount-code branching with policy objects.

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


def discount_policy_from_code(code: str) -> DiscountPolicy:
    policies: dict[str, DiscountPolicy] = {
        "PERCENT10": PercentageDiscount(Decimal("0.10")),
        "PERCENT20": PercentageDiscount(Decimal("0.20")),
        "STAFF": StaffDiscount(),
    }
    return policies.get(code, NoDiscount())
```

Update `PricingService` so `calculate_breakdown` and `calculate_total` accept a `DiscountPolicy` instead of a string:

```python
    def calculate_breakdown(
        self,
        items: list[BasketItem],
        discount_policy: DiscountPolicy,
    ) -> PricingBreakdown:
        subtotal = sum((item.product.unit_price * item.quantity for item in items), Decimal("0"))
        discount = discount_policy.calculate_discount(subtotal)
        after_discount = subtotal - discount
        tax = after_discount * self.TAX_RATE
        total = after_discount + tax
        return PricingBreakdown(subtotal, discount, tax, total)

    def calculate_total(self, items: list[BasketItem], discount_policy: DiscountPolicy) -> Decimal:
        return self.calculate_breakdown(items, discount_policy).total
```

Then update `CheckoutUseCase.execute()` to translate the incoming code at the boundary:

```python
from use_cases.discount_policy import discount_policy_from_code

discount_policy = discount_policy_from_code(request.discount_code)
total = self._pricing.calculate_total(basket.items, discount_policy)
```

`PricingService` is now closed for modification when new discount policies are added. The small code-to-policy mapping is kept outside the calculation service.

---

### 3️⃣ Step 3 — Fix ISP: Keep the Pricing Interface Small

The starter file's `IPricingService` exposes helper methods:

- `get_tax_rate`
- `apply_discount_percent`
- `apply_tax_rate`

The clients need two meaningful pricing operations: calculate the final total, and calculate the full breakdown for presentation.

Create or update `use_cases/pricing_interfaces.py` with a focused protocol. Keep `PricingBreakdown` in `use_cases/pricing_models.py`; the interface file should contain the port contract, not the value object definition.

```python
from decimal import Decimal
from typing import Protocol
from entities.basket import BasketItem
from use_cases.discount_policy import DiscountPolicy
from use_cases.pricing_models import PricingBreakdown

class IPricingService(Protocol):
    def calculate_total(
        self,
        items: list[BasketItem],
        discount_policy: DiscountPolicy,
    ) -> Decimal: ...

    def calculate_breakdown(
        self,
        items: list[BasketItem],
        discount_policy: DiscountPolicy,
    ) -> PricingBreakdown: ...
```

Do not carry over the helper methods from `pricing_module_v1.py`. If a concrete pricing service needs helpers internally, keep them private.

> 💡 **Tip:** You have defined the protocol here, but `CheckoutUseCase` still constructs `PricingService()` directly. That remaining DIP violation is fixed in CA-10, where Dependency Injection is the main topic.

---

## 📦 Deliverable

1. 📄 `use_cases/pricing_service.py` — clean `PricingService`, no `print()` calls, no discount-code `if/elif` chain
2. 📄 `use_cases/discount_policy.py` — `DiscountPolicy` ABC with concrete policies and `discount_policy_from_code`
3. 📄 `use_cases/pricing_models.py` — `PricingBreakdown` pricing value object
4. 📄 `use_cases/pricing_interfaces.py` — focused `IPricingService` Protocol with `calculate_total` and `calculate_breakdown`
5. 📄 `gateways/pricing_presenter.py` — formats `PricingBreakdown`
6. ✅ `CheckoutUseCase` still accepts `discount_code` on `CheckoutRequest` and translates it to a `DiscountPolicy`
7. ✅ `python main.py` still checks out a basket successfully

---

> 🏗️ *SOLID is not about adding more classes for their own sake. Each refactoring here gives one responsibility, one reason to change, and one clear dependency direction.*
