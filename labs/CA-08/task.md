# 🧪 Lab CA-08 — SOLID: Fix the Pricing Module

> 👤 **Individual Exercise** &nbsp;|&nbsp; 🗂️ Topic: Design Principles · SOLID &nbsp;|&nbsp; 📐 Artifacts: `use_cases/pricing_module_v1.py` · `use_cases/pricing_service.py` · `use_cases/discount_policy.py` · `use_cases/pricing_interfaces.py` · `gateways/pricing_presenter.py`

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

Open `use_cases/dtos.py`. Add one field to `CheckoutRequest`:

```python
@dataclass
class CheckoutRequest:
    basket_id: str
    discount_code: str = ""   # ← add this line
```

This field lets the caller pass a discount code all the way through to the pricing service.

---

### 0c — Wire `PricingService` into `CheckoutUseCase`

Open `use_cases/checkout_use_case.py` and apply the following three changes (marked with `# ← NEW`):

```python
from decimal import Decimal
from use_cases.basket_repository import IBasketRepository
from use_cases.dtos import CheckoutRequest, CheckoutResponse
from use_cases.pricing_module_v1 import PricingService   # ← NEW


class CheckoutUseCase:

    def __init__(self, basket_repository: IBasketRepository) -> None:
        self._basket_repo = basket_repository
        self._pricing = PricingService()   # ← NEW  (DIP violation: hard-coded dependency)

    def execute(self, request: CheckoutRequest) -> CheckoutResponse:
        basket = self._basket_repo.find_by_id(request.basket_id)
        if basket is None or not basket.items:
            raise ValueError("Basket is empty or not found")

        # ← NEW: print line items using PricingService
        # SRP violation: formatting logic lives inside PricingService, not a presenter
        print(f"\n  Basket {request.basket_id}")
        print(f"  {'-' * 36}")
        for item in basket.items:
            print(f"  {self._pricing.format_line_item(item)}")
        print(f"  {'-' * 36}")

        # calculate_total prints the pricing summary internally (SRP violation)
        total = self._pricing.calculate_total(basket.items, request.discount_code)  # ← NEW
        print()

        return CheckoutResponse(basket_id=request.basket_id, total=total)
```

> **What you just introduced:** `self._pricing = PricingService()` is a **DIP violation** — `CheckoutUseCase` now depends directly on a concrete class instead of an abstraction. You will fix this in Step 4.

---

### 0d — Pass a discount code in `main.py`

Find the line in `main.py` where you call checkout and add a discount code:

```python
# before
checkout_use_case.execute(CheckoutRequest(basket_id="B001"))

# after
checkout_use_case.execute(CheckoutRequest(basket_id="B001", discount_code="PERCENT10"))
```

---

### 0e — Run and verify

```
python main.py
```

Expected output (your product names and prices will differ):

```
  Basket B001
  ------------------------------------
  Whole Milk 1L x3  €2.67
  Sourdough Bread x1  €2.49
  Butter 250g x2  €3.58
  ------------------------------------
  Subtotal:  €8.74
  Discount:  -€0.87
  VAT:       €1.49
  Total:     €9.36
```

The system is using the bad pricing module. **Commit this state** — you will refactor from here.

---

## 🔍 Violations at a Glance

Before writing any fix, locate each violation in the code:

| Principle | Location | Symptom |
|-----------|----------|---------|
| **SRP** | `PricingService._print_summary` and `format_line_item` | Service calculates prices _and_ formats output |
| **OCP** | `PricingService.calculate_total` (the `if/elif` chain) | Adding a new discount requires editing this method |
| **ISP** | `IBasketOperations` | Seven abstract methods; most implementors need at most three |
| **DIP** | `CheckoutUseCase.__init__` (added in Step 0c) | Depends on concrete `PricingService`, not an abstraction |

---

## ✅ Your Tasks

### 1️⃣ Step 1 — Fix SRP: Split Calculation from Formatting

`PricingService.calculate_total` computes a price **and** prints the result. These are two reasons to change the class. Extract all formatting into a separate class in the gateways layer.

Create `gateways/pricing_presenter.py`:

```python
from decimal import Decimal


class PricingPresenter:

    def format_line_item(self, item) -> str:
        price = item.product.unit_price * item.quantity
        return f"{item.product.name} x{item.quantity}  €{price:.2f}"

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

Then in `PricingService`:
- Remove `_print_summary` and `format_line_item` entirely.
- `calculate_total` must return the total without printing anything.

Update `CheckoutUseCase.execute()` to call `PricingPresenter.format_summary` and print its result — the use case controls output, not the service.

---

### 2️⃣ Step 2 — Fix OCP: Introduce a `DiscountPolicy` ABC

The `if/elif` chain in `calculate_total` forces you to edit the method every time a new promotion is added. Replace it with an abstract base class that each discount type implements independently.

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

Update `PricingService.calculate_total` to accept a `DiscountPolicy` parameter instead of a string. Remove the `if/elif` chain. Adding `BlackFridayDiscount` in the future requires only a new class — not a change to `PricingService`.

Update `main.py` to pass `PercentageDiscount(Decimal("0.10"))` instead of the string `"PERCENT10"`.

---

### 3️⃣ Step 3 — Fix ISP: Split the Fat Interface

`IBasketOperations` forces every implementor to define seven methods, including `generate_receipt` and `persist_basket` which belong in completely different layers. Split it into two focused interfaces.

Create `use_cases/pricing_interfaces.py`:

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

Delete `IBasketOperations` from `pricing_module_v1.py`. Any existing implementors must now implement only the interface they actually need.

---

### 4️⃣ Step 4 — Fix DIP: Inject `PricingService` via the Constructor

`CheckoutUseCase.__init__` creates a `PricingService()` internally (you added this in Step 0c). This means you cannot swap the pricing implementation without editing `CheckoutUseCase`. Add an abstract protocol to `use_cases/pricing_interfaces.py` so the use case depends on an abstraction:

```python
from typing import Protocol
from decimal import Decimal


class IPricingService(Protocol):
    def calculate_total(self, items, discount_policy) -> Decimal: ...
```

Create `use_cases/pricing_service.py` containing the clean `PricingService` that results from your SRP and OCP fixes. It should:
- Accept a `DiscountPolicy` in `calculate_total`
- Return a `Decimal`
- Contain no `print()` calls

Update `CheckoutUseCase.__init__` to accept an `IPricingService` parameter instead of constructing one:

```python
def __init__(self, basket_repository: IBasketRepository, pricing: IPricingService) -> None:
    self._basket_repo = basket_repository
    self._pricing = pricing
```

Wire the dependency in `main.py`:

```python
pricing_service = PricingService()
checkout_use_case = CheckoutUseCase(basket_repo, pricing_service)
```

> 💡 `Protocol` (from `typing`) is Python's structural typing mechanism — a class satisfies a Protocol if it has the right methods, without needing to inherit from it. This is more flexible than ABC for dependency inversion at layer boundaries.

---

## 📦 Deliverable

1. 📄 `use_cases/discount_policy.py` — `DiscountPolicy` ABC with `NoDiscount`, `PercentageDiscount`, `StaffDiscount`
2. 📄 `use_cases/pricing_interfaces.py` — `IBasketMutations`, `IBasketPricing`, `IPricingService` Protocol
3. 📄 `use_cases/pricing_service.py` — clean `PricingService`: no `print()` calls, accepts a `DiscountPolicy`
4. 📄 `gateways/pricing_presenter.py` — `PricingPresenter` with `format_line_item` and `format_summary`
5. ✅ `CheckoutUseCase.__init__` accepts `IPricingService`, not a concrete class
6. ✅ `PricingService.calculate_total` contains no `if/elif` discount chain and no `print()` calls
7. ✅ `python main.py` produces the same pricing output as before Step 1

---

> 🏗️ *Each SOLID fix narrows the blast radius of a future change. After this lab, adding a new promotion type is a new file — not a search-and-replace across the codebase.*
