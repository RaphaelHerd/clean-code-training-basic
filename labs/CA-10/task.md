# 🧪 Lab CA-10 — DI & IoC: Inject Pricing and Expose Breakdowns

> 👤 **Individual Exercise** &nbsp;|&nbsp; 🗂️ Topic: Design Principles · Dependency Injection · Inversion of Control &nbsp;|&nbsp; 📐 Artifacts: updated `use_cases/checkout_use_case.py` · `use_cases/pricing_breakdown_use_case.py` · updated `gateways/basket_controller.py` · `use_cases/zero_pricing_service.py` · updated `main.py`

---

## 📖 Context

CA-08 cleaned up the pricing module itself. `PricingService` no longer prints, no longer contains a discount-code `if/elif` chain, and exposes a focused pricing protocol.

One problem intentionally remains: `CheckoutUseCase` still constructs `PricingService()` directly. That means the use case controls which implementation it uses.

**Dependency Injection** and **Inversion of Control** solve this. The use case depends on `IPricingService`; the assembly layer (`main.py`) decides which concrete implementation to inject.

This lab also makes the pricing breakdown visible again without putting formatting back into the service or letting the controller reach into pricing internals. The pricing service calculates a `PricingBreakdown` value object inside the use case layer, `PricingBreakdownUseCase` maps it to a `PricingBreakdownResponse` DTO, and `PricingPresenter` formats that DTO.

---

## ✅ Your Tasks

### 🔍 Step 1 — Verify the Pricing Contract

Open `use_cases/pricing_models.py` and `use_cases/pricing_interfaces.py`. The model file should hold the pricing value object:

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

The interface file should expose exactly two operations:

```python
from decimal import Decimal
from typing import Protocol

from use_cases.discount_policy import DiscountPolicy
from use_cases.pricing_models import PricingBreakdown


class IPricingService(Protocol):
    def calculate_total(
        self,
        items: list,
        discount_policy: DiscountPolicy,
    ) -> Decimal: ...

    def calculate_breakdown(
        self,
        items: list,
        discount_policy: DiscountPolicy,
    ) -> PricingBreakdown: ...
```

This is the ISP result from CA-08: clients depend on meaningful operations, not internal helper methods.

> 💡 **Tip:** Protocols are structural. `PricingService` does not need to inherit from `IPricingService`; it satisfies the protocol by having the right methods.

---

### ✏️ Step 2 — Inject `IPricingService` into `CheckoutUseCase`

Open `use_cases/checkout_use_case.py`. Add `IPricingService` as a constructor parameter and remove the internal `PricingService()` construction.

```python
class CheckoutUseCase:

    def __init__(
        self,
        basket_repository: BasketRepository,
        pricing_service: IPricingService,
    ) -> None:
        self._basket_repo = basket_repository
        self._pricing = pricing_service

```

The important line is the one that disappeared: there is no `PricingService()` constructor call inside the use case.

---

### 🔧 Step 3 — Write a `ZeroPricingService` Stub

Create `use_cases/zero_pricing_service.py`. This stub always returns zero values. It is not a real pricing implementation — it exists to demonstrate that the use case and controller have no idea which implementation they receive.

```python
from decimal import Decimal

from use_cases.discount_policy import DiscountPolicy
from use_cases.pricing_models import PricingBreakdown


class ZeroPricingService:
    """Stub pricing service used to demonstrate dependency swapping."""

    def calculate_total(
        self,
        items: list[BasketItem],
        discount_policy: DiscountPolicy,
    ) -> Decimal:
        return Decimal("0")

    def calculate_breakdown(
        self,
        items: list[BasketItem],
        discount_policy: DiscountPolicy,
    ) -> PricingBreakdown:
        return PricingBreakdown(
            subtotal=Decimal("0"),
            discount=Decimal("0"),
            tax=Decimal("0"),
            total=Decimal("0"),
        )
```

---

### 🧾 Step 4 — Add Pricing Breakdown DTOs and Use Case

The bad CA-08 starter printed pricing details from inside `PricingService`. After the SRP refactor, the service should only calculate the breakdown. The controller must not access `PricingService` or `BasketRepository` directly; it should call a use case and receive a DTO.

Open `use_cases/dto.py` and add two DTOs:

```python
@dataclass
class PricingBreakdownRequest:
    basket_id: str
    discount_code: str = ""


@dataclass
class PricingBreakdownResponse:
    basket_id: str
    subtotal: Decimal
    discount: Decimal
    tax: Decimal
    total: Decimal
```

`PricingBreakdown` remains in `use_cases/pricing_models.py` because it is the pricing port's internal value object. `PricingBreakdownRequest` and `PricingBreakdownResponse` live in `use_cases/dto.py` because they cross the use-case boundary.

Then create `use_cases/pricing_breakdown_use_case.py`:

```python
from use_cases.discount_policy import discount_policy_from_code
from use_cases.dto import PricingBreakdownRequest, PricingBreakdownResponse
from use_cases.pricing_interfaces import IPricingService
from use_cases.repositories import BasketRepository

class PricingBreakdownUseCase:

    def __init__(
        self,
        basket_repository: BasketRepository,
        pricing_service: IPricingService,
    ) -> None:
        self._basket_repo = basket_repository
        self._pricing = pricing_service

    def execute(self, request: PricingBreakdownRequest) -> PricingBreakdownResponse:
        basket = self._basket_repo.find_by_id(request.basket_id)
        if basket is None:
            raise ValueError(f"Basket '{request.basket_id}' not found")
        if not basket.items:
            raise ValueError("Cannot price an empty basket")

        discount_policy = discount_policy_from_code(request.discount_code)
        breakdown = self._pricing.calculate_breakdown(basket.items, discount_policy)
        return PricingBreakdownResponse(
            basket_id=basket.id,
            subtotal=breakdown.subtotal,
            discount=breakdown.discount,
            tax=breakdown.tax,
            total=breakdown.total,
        )
```

Now update `gateways/pricing_presenter.py` so it formats the response DTO, not the internal `PricingBreakdown` value object:

```python
from use_cases.dto import PricingBreakdownResponse

class PricingPresenter:
    def format_summary(self, response: PricingBreakdownResponse) -> str:
        lines = [
            f"  Subtotal:  €{response.subtotal:.2f}",
            f"  Discount:  -€{response.discount:.2f}",
            f"  VAT:       €{response.tax:.2f}",
            f"  Total:     €{response.total:.2f}",
        ]
        return "\n".join(lines)
```

Finally, update `gateways/basket_controller.py`. The controller may depend on use cases and presenters in this lab, but it must not depend on `BasketRepository` or `IPricingService`.

```python
class BasketController:
    def __init__(
        self,
        add_use_case: AddToBasketUseCase,
        checkout_use_case: CheckoutUseCase,
        pricing_breakdown_use_case: PricingBreakdownUseCase,
        presenter: BasketPresenter,
        pricing_presenter: PricingPresenter,
    ) -> None:
        self._add = add_use_case
        self._checkout = checkout_use_case
        self._pricing_breakdown = pricing_breakdown_use_case
        self._presenter = presenter
        self._pricing_presenter = pricing_presenter


    def get_pricing_breakdown(self, basket_id: str, discount_code: str = "") -> None:
        request = PricingBreakdownRequest(
            basket_id=basket_id,
            discount_code=discount_code,
        )
        response = self._pricing_breakdown.execute(request)
        print(self._pricing_presenter.format_summary(response))
```

> 💡 **Tip:** This is the boundary rule in motion: pricing calculation stays behind a use case, DTOs cross outward, and the gateway only coordinates input and presentation.

---

### 🔌 Step 5 — Update `main.py` and Demonstrate IoC

Open `main.py`. Instantiate the pricing service, the pricing breakdown use case, the pricing presenter, and inject them:

```python
from gateways.pricing_presenter import PricingPresenter
from use_cases.pricing_breakdown_use_case import PricingBreakdownUseCase
from use_cases.pricing_service import PricingService
# from use_cases.zero_pricing_service import ZeroPricingService


pricing_service = PricingService()
# pricing_service = ZeroPricingService()  # swap this one line

add_use_case = AddToBasketUseCase(basket_repo, product_repo)
checkout_use_case = CheckoutUseCase(basket_repo, pricing_service)
pricing_breakdown_use_case = PricingBreakdownUseCase(basket_repo, pricing_service)

presenter = BasketPresenter()
pricing_presenter = PricingPresenter()
controller = BasketController(
    add_use_case,
    checkout_use_case,
    pricing_breakdown_use_case,
    presenter,
    pricing_presenter
)
```

After adding items, print the breakdown before checkout:

```python
print("\n── Pricing breakdown ─────────────────")
controller.get_pricing_breakdown("basket-1", discount_code="PERCENT10")

print("\n── Checkout ──────────────────────────")
controller.checkout("basket-1", discount_code="PERCENT10")
```

Run `main.py` with `PricingService` and confirm the receipt total is correct. Then swap to `ZeroPricingService` by changing only one line. Run again and confirm both the breakdown and checkout total become `€0.00`.

---

### 🔍 Step 6 — Verify the Blast Radius

Confirm that the implementation swap affects only the assembly point:

| File | Should it change when swapping implementation? | Why |
|---|---:|---|
| `main.py` | ✅ Yes | Chooses the concrete pricing implementation |
| `CheckoutUseCase` | ❌ No | Depends only on `IPricingService` |
| `PricingBreakdownUseCase` | ❌ No | Depends only on `IPricingService` |
| `BasketController` | ❌ No | Depends on use cases and presenters, not pricing internals |
| `BasketPresenter` | ❌ No | Formats checkout responses |
| `PricingPresenter` | ❌ No | Formats any valid `PricingBreakdownResponse` |

---

## 📦 Deliverable

1. 📄 `use_cases/pricing_models.py` — `PricingBreakdown` value object
2. 📄 `use_cases/pricing_interfaces.py` — `IPricingService` exposes `calculate_total` and `calculate_breakdown`
3. 📄 `use_cases/checkout_use_case.py` — accepts `IPricingService` via constructor and still uses `discount_code`
4. 📄 `use_cases/zero_pricing_service.py` — stub that returns zero totals and a zero breakdown
5. 📄 `use_cases/dto.py` — adds `PricingBreakdownRequest` and `PricingBreakdownResponse`
6. 📄 `use_cases/pricing_breakdown_use_case.py` — returns a `PricingBreakdownResponse` without exposing `PricingService` to gateways
7. 📄 `gateways/basket_controller.py` — adds `get_pricing_breakdown` by calling the new use case
8. 📄 `main.py` — demonstrates both breakdown output and one-line pricing implementation swap
9. ✅ Swapping the pricing implementation requires changing exactly one line in `main.py`

---

> 🔄 *Inversion of Control means the business logic no longer decides what tools it uses — the assembly layer decides. That shift makes each component independently replaceable.*
