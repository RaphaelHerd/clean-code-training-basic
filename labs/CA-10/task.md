# 🧪 Lab CA-10 — DI & IoC: Integrate PricingService into CheckoutUseCase

> 👤 **Individual Exercise** &nbsp;|&nbsp; 🗂️ Topic: Design Principles · Dependency Injection · Inversion of Control &nbsp;|&nbsp; 📐 Artifacts: updated `use_cases/checkout_use_case.py` · updated `main.py`

---

## 📖 Context

`CheckoutUseCase` calculated the basket total by calling `basket.total_price` directly when building the `CheckoutResponse`. This works for simple addition, but pricing in a real ALDI system involves promotions, VAT, and tier-based discounts — logic that now lives in `PricingService`. 

The DIP fix in the previous lab identified the problem: `CheckoutUseCaseV1` hard-codes `self._pricing = PricingService()` in its constructor. This creates a **concrete dependency** inside the use case — the use case controls which pricing implementation it uses, rather than receiving it from outside.

**Dependency Injection** and **Inversion of Control** solve this: the client (use case) depends only on an interface (`IPricingService`). The injector (`main.py`) decides which concrete class satisfies that interface. The use case never calls a constructor for its dependencies.

After this lab, swapping the entire pricing strategy requires changing exactly one line in `main.py`.

---

## ✅ Your Tasks

### 🔌 Step 1 — Add `IPricingService` to the Use Cases Layer

Open `use_cases/pricing_interfaces.py`. Add the `IPricingService` Protocol that `CheckoutUseCase` will depend on:

```python
from typing import Protocol
from decimal import Decimal
from use_cases.discount_policy import DiscountPolicy


class IPricingService(Protocol):
    def calculate_total(
        self, items: list, discount_policy: DiscountPolicy
    ) -> Decimal: ...
```

This Protocol lives in `use_cases/` — the inner layer defines the contract, the outer layer implements it.

---

### ✏️ Step 2 — Update `CheckoutUseCase`

Open `use_cases/checkout_use_case.py`. Add `IPricingService` as a constructor parameter and replace the `basket.total_price` call with a call to the injected service. Import `NoDiscount` as the default policy when none is supplied.

```python
from decimal import Decimal
from entities.basket import Basket
from use_cases.repositories import BasketRepository
from use_cases.pricing_interfaces import IPricingService
from use_cases.discount_policy import DiscountPolicy, NoDiscount
from use_cases.dto import CheckoutRequest, CheckoutResponse


class CheckoutUseCase:

    def __init__(
        self,
        basket_repository: BasketRepository,
        pricing_service: IPricingService,
    ) -> None:
        self._basket_repo = basket_repository
        self._pricing = pricing_service

    def execute(self, request: CheckoutRequest) -> CheckoutResponse:
        basket = self._basket_repo.find_by_id(request.basket_id)

        if basket is None:
            raise ValueError(f"Basket '{request.basket_id}' not found")
        if not basket.items:
            raise ValueError("Cannot check out an empty basket")

        total = self._pricing.calculate_total(basket.items, NoDiscount())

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

### 🔧 Step 3 — Write a `ZeroPricingService` Stub

Create `use_cases/zero_pricing_service.py`. This stub always returns `Decimal("0")`. It is not a real pricing implementation — it exists to demonstrate IoC: the use case has no idea it is receiving a stub.

```python
from decimal import Decimal
from use_cases.discount_policy import DiscountPolicy


class ZeroPricingService:
    """Stub pricing service that returns zero for any basket.
    Used to demonstrate dependency swapping — not for production use.
    """

    def calculate_total(self, items: list, discount_policy: DiscountPolicy) -> Decimal:
        return Decimal("0")
```

---

### 🔌 Step 4 — Update `main.py` and Demonstrate IoC

Open `main.py`. Instantiate `PricingService` and inject it into `CheckoutUseCase`. Then demonstrate IoC by swapping to `ZeroPricingService` with a single line change.

```python
from use_cases.pricing_service import PricingService
from use_cases.discount_policy import NoDiscount

# Normal wiring
pricing_service = PricingService()

# Swap this one line to use the stub — nothing else changes:
# pricing_service = ZeroPricingService()

checkout_use_case = CheckoutUseCase(basket_repo, pricing_service)
```

Run `main.py` with `PricingService` and confirm the receipt total is correct. Then swap to `ZeroPricingService` and confirm the total becomes `€0.00` — with no other code changed.

> 💡 **Tip:** This is Inversion of Control in action. The use case does not control which pricing service it uses — `main.py` does. The control has been inverted: from the object itself to the assembly point.

---

## 📦 Deliverable

1. 📄 `use_cases/pricing_interfaces.py` — `IPricingService` Protocol added
2. 📄 `use_cases/checkout_use_case.py` — accepts `IPricingService` via constructor, calls `pricing_service.calculate_total`
3. 📄 `use_cases/zero_pricing_service.py` — stub that always returns `Decimal("0")`
4. 📄 `main.py` — injects `PricingService`; swap to `ZeroPricingService` demonstrated
5. ✅ Swapping the pricing implementation requires changing exactly one line in `main.py`

---

> 🔄 *Inversion of Control means the business logic no longer decides what tools it uses — the assembly layer decides. This single shift makes every component independently replaceable.*
