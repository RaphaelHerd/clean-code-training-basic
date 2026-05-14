# 🧪 Lab CA-13 — Creational Patterns: Promotion Factory & Receipt Builder

> 👤 **Individual Exercise** &nbsp;|&nbsp; 🗂️ Topic: Design Patterns · Abstract Factory · Builder &nbsp;|&nbsp; 📐 Artifacts: `entities/promotions.py` · `use_cases/promotion_factory.py` · `gateways/receipt_builder.py` · updated use case and presenter

---

## 📖 Context

Two creational patterns are applied in this lab.

The **Abstract Factory** solves a creation problem: `CheckoutUseCase` needs to apply promotions at checkout, but it must not contain `if` statements that decide which promotion object to construct — that would violate OCP. A `PromotionFactory` centralises object creation so the use case calls `factory.create("PERCENT10")` and receives a ready-to-use `Promotion` without knowing the class name.

The **Builder** solves an assembly problem: a receipt is not a single string but a structured document assembled from parts — header, line items, discount lines, separator, total, and sign-off. A `ReceiptBuilder` makes the assembly explicit and reusable, replacing the ad-hoc list-joining in `BasketPresenter`.

The constructor in `CheckoutUseCase` gains one more parameter (`PromotionFactory`) and the `execute` method gains promotion logic.

---

## ✅ Your Tasks

### 🎟️ Step 1 — Define the `Promotion` ABC and Concrete Promotions

Create `entities/promotions.py`. A `Promotion` is a domain concept — it belongs in the entities layer because it is a pure business rule with no infrastructure dependency.

```python
from abc import ABC, abstractmethod
from decimal import Decimal

class Promotion(ABC):

    @property
    @abstractmethod
    def description(self) -> str: ...

    @abstractmethod
    def apply(self, subtotal: Decimal) -> Decimal:
        """Returns the discount amount (positive value to subtract from subtotal)."""
        ...


class PercentageOffPromotion(Promotion):
    def __init__(self, rate: Decimal, label: str) -> None:
        self._rate = rate
        self._label = label

    @property
    def description(self) -> str:
        return self._label

    def apply(self, subtotal: Decimal) -> Decimal:
        return subtotal * self._rate


class BuyOneGetOneFreePromotion(Promotion):
    """Gives 50 % off the total (approximation of BOGO for a mixed basket)."""

    @property
    def description(self) -> str:
        return "Buy One Get One Free"

    def apply(self, subtotal: Decimal) -> Decimal:
        return subtotal * Decimal("0.50")


class FreeDeliveryPromotion(Promotion):
    """Removes a fixed delivery charge of €2.99."""

    DELIVERY_CHARGE = Decimal("2.99")

    @property
    def description(self) -> str:
        return "Free Delivery"

    def apply(self, subtotal: Decimal) -> Decimal:
        return min(subtotal, self.DELIVERY_CHARGE)
```

---

### 🏭 Step 2 — Write `PromotionFactory`

Create `use_cases/promotion_factory.py`. The factory maps string promotion codes to `Promotion` instances. `CheckoutUseCase` will call `factory.create(code)` — it never calls a `Promotion` constructor directly.

```python
from decimal import Decimal
from entities.promotions import (
    Promotion, PercentageOffPromotion,
    BuyOneGetOneFreePromotion, FreeDeliveryPromotion,
)


class PromotionFactory:

    def create(self, code: str) -> Promotion:
        promotions: dict[str, Promotion] = {
            "PERCENT10":   PercentageOffPromotion(Decimal("0.10"), "10% Off"),
            "PERCENT20":   PercentageOffPromotion(Decimal("0.20"), "20% Off"),
            "BOGO":        BuyOneGetOneFreePromotion(),
            "FREEDEL":     FreeDeliveryPromotion(),
        }
        if code not in promotions:
            raise ValueError(f"Unknown promotion code: '{code}'")
        return promotions[code]
```

> 💡 **Tip:** The factory rebuilds the dict on every call here for clarity. In a production system you would cache it. For this workshop the clean structure matters more than micro-optimisation.

---

### 🧾 Step 3 — Write `ReceiptBuilder`

Create `gateways/receipt_builder.py`. The builder assembles a receipt string step by step. Each method adds one section and returns `self`, enabling a fluent interface.

```python
from decimal import Decimal


class ReceiptBuilder:

    def __init__(self) -> None:
        self._parts: list[str] = []

    def add_header(self) -> "ReceiptBuilder":
        self._parts.append("=== ALDI ShopFast Receipt ===")
        return self

    def add_items(self, receipt_lines: list[str]) -> "ReceiptBuilder":
        self._parts.extend(receipt_lines)
        return self

    def add_separator(self) -> "ReceiptBuilder":
        self._parts.append("──────────────────────────")
        return self

    def add_promotion(self, description: str, discount: Decimal) -> "ReceiptBuilder":
        self._parts.append(f"  {description}:  -€{discount:.2f}")
        return self

    def add_total(self, total: Decimal) -> "ReceiptBuilder":
        self._parts.append(f"TOTAL:  €{total:.2f}")
        return self

    def add_sign_off(self) -> "ReceiptBuilder":
        self._parts.append("Thank you for shopping at ALDI!")
        return self

    def build(self) -> str:
        return "\n".join(self._parts)
```

---

### ✏️ Step 4 — Update the DTOs, `CheckoutUseCase`, and `PricingBreakdownUseCase`

Promotions enter the application through request DTOs, flow through the use cases, and are passed in by the controller. Update them in that order so every boundary speaks the same language.

**First**, open `use_cases/dto.py`. Replace `discount_code` on `CheckoutRequest` with `promotion_code`. Do the same for `PricingBreakdownRequest`: the pricing breakdown boundary should now speak the same promotion language as checkout. Then add `promo_description` and `discount` to `CheckoutResponse` so the presenter can render the discount line on the receipt. Keep the shape of `PricingBreakdownResponse` unchanged; it still returns the subtotal, discount, tax, and total across the use-case boundary.

```python
@dataclass
class CheckoutRequest:
    basket_id: str
    promotion_code: str = ""


@dataclass
class CheckoutResponse:
    basket_id: str
    item_count: int
    total_price: Decimal
    receipt_lines: list[str] = field(default_factory=list)
    promo_description: str = ""
    discount: Decimal = Decimal("0")


@dataclass
class PricingBreakdownRequest:
    basket_id: str
    promotion_code: str = ""


@dataclass
class PricingBreakdownResponse:
    basket_id: str
    subtotal: Decimal
    discount: Decimal
    tax: Decimal
    total: Decimal
```

**Then**, open `use_cases/checkout_use_case.py`. Remove any remaining `discount_policy_from_code(request.discount_code)` usage. Add a `PromotionFactory` constructor parameter (alongside the `IPricingService`) and apply the promotion in `execute`.

```python
from decimal import Decimal
from use_cases.repositories import BasketRepository
from use_cases.pricing_interfaces import IPricingService
from use_cases.discount_policy import NoDiscount
from use_cases.promotion_factory import PromotionFactory
from use_cases.dto import CheckoutRequest, CheckoutResponse


class CheckoutUseCase:

    def __init__(
        self,
        basket_repository: BasketRepository,
        pricing_service: IPricingService,
        promotion_factory: PromotionFactory,
    ) -> None:
        self._basket_repo = basket_repository
        self._pricing = pricing_service
        self._promo_factory = promotion_factory

    def execute(self, request: CheckoutRequest) -> CheckoutResponse:
        basket = self._basket_repo.find_by_id(request.basket_id)

        if basket is None:
            raise ValueError(f"Basket '{request.basket_id}' not found")
        if not basket.items:
            raise ValueError("Cannot check out an empty basket")

        subtotal = self._pricing.calculate_total(basket.items, NoDiscount())
        discount = Decimal("0")
        promo_description = ""

        if request.promotion_code:
            promotion = self._promo_factory.create(request.promotion_code)
            discount = promotion.apply(subtotal)
            promo_description = promotion.description

        total = subtotal - discount

        return CheckoutResponse(
            basket_id=basket.id,
            item_count=len(basket.items),
            total_price=total,
            receipt_lines=[
                f"{item.product.name} x{item.quantity}  €{item.subtotal:.2f}"
                for item in basket.items
            ],
            promo_description=promo_description,
            discount=discount,
        )
```

**Next**, open `use_cases/pricing_breakdown_use_case.py`. It should also receive `PromotionFactory` and apply promotions through the factory. The gateway still asks a use case for a `PricingBreakdownResponse`; it must not reach into `PricingService` or construct promotions itself.

```python
from decimal import Decimal
from use_cases.repositories import BasketRepository
from use_cases.pricing_interfaces import IPricingService
from use_cases.discount_policy import NoDiscount
from use_cases.promotion_factory import PromotionFactory
from use_cases.dto import PricingBreakdownRequest, PricingBreakdownResponse


class PricingBreakdownUseCase:

    def __init__(
        self,
        basket_repository: BasketRepository,
        pricing_service: IPricingService,
        promotion_factory: PromotionFactory,
    ) -> None:
        self._basket_repo = basket_repository
        self._pricing = pricing_service
        self._promo_factory = promotion_factory

    def execute(self, request: PricingBreakdownRequest) -> PricingBreakdownResponse:
        basket = self._basket_repo.find_by_id(request.basket_id)
        if basket is None:
            raise ValueError(f"Basket '{request.basket_id}' not found")
        if not basket.items:
            raise ValueError("Cannot price an empty basket")

        breakdown = self._pricing.calculate_breakdown(basket.items, NoDiscount())
        discount = Decimal("0")

        if request.promotion_code:
            promotion = self._promo_factory.create(request.promotion_code)
            discount = promotion.apply(breakdown.total)

        return PricingBreakdownResponse(
            basket_id=basket.id,
            subtotal=breakdown.subtotal,
            discount=discount,
            tax=breakdown.tax,
            total=breakdown.total - discount,
        )
```

Now update the controller boundary. Open `gateways/basket_controller.py` and rename the remaining `discount_code` parameter to `promotion_code` for pricing breakdown. Also let `checkout` accept the optional promotion code and pass it into `CheckoutRequest`.

```python
def checkout(self, basket_id: str, promotion_code: str = "") -> None:
    request = CheckoutRequest(basket_id=basket_id, promotion_code=promotion_code)
    response = self._service.checkout(request)
    print(self._presenter.format_receipt(response))


def get_pricing_breakdown(self, basket_id: str, promotion_code: str = "") -> None:
    request = PricingBreakdownRequest(
        basket_id=basket_id,
        promotion_code=promotion_code,
    )
    response = self._service.get_pricing_breakdown(request)
    print(self._pricing_presenter.format_summary(response))
```

Only after the DTOs, use cases, and controller agree on `promotion_code`, update `main.py` to pass the same `PromotionFactory` instance when constructing both use cases:

```python
from use_cases.promotion_factory import PromotionFactory

promotion_factory = PromotionFactory()
checkout_use_case = CheckoutUseCase(basket_repo, pricing_service, promotion_factory)
pricing_breakdown_use_case = PricingBreakdownUseCase(
    basket_repo,
    pricing_service,
    promotion_factory,
)
```

---

### ✏️ Step 5 — Update `BasketPresenter`

Open `gateways/basket_presenter.py`. Replace the inline receipt string assembly in `format_receipt` with the `ReceiptBuilder`. Add the promotion line conditionally — only when a discount was actually applied.

```python
from gateways.receipt_builder import ReceiptBuilder

def format_receipt(self, response: CheckoutResponse) -> str:
    builder = (
        ReceiptBuilder()
        .add_header()
        .add_items(response.receipt_lines)
        .add_separator()
    )
    if response.discount:
        builder.add_promotion(response.promo_description, response.discount)
    builder.add_total(response.total_price)
    builder.add_sign_off()
    return builder.build()
```

With no promotion code the output is byte-for-byte identical to the presenter from earlier labs. With a code such as `"PERCENT10"`, a discount line appears between the separator and the total.

---

## 📦 Deliverable

1. 📄 `entities/promotions.py` — `Promotion` ABC with `PercentageOffPromotion`, `BuyOneGetOneFreePromotion`, `FreeDeliveryPromotion`
2. 📄 `use_cases/promotion_factory.py` — `PromotionFactory` mapping codes to `Promotion` instances
3. 📄 `gateways/receipt_builder.py` — fluent `ReceiptBuilder`
4. 📄 `use_cases/checkout_use_case.py` — applies promotion from factory; no direct `Promotion` constructor call
5. 📄 `use_cases/pricing_breakdown_use_case.py` — applies the same promotion rule and returns a `PricingBreakdownResponse`
6. 📄 `gateways/basket_controller.py` — accepts `promotion_code` and passes it into checkout and pricing breakdown requests
7. 📄 `gateways/basket_presenter.py` — `format_receipt` uses `ReceiptBuilder`
8. ✅ Running `main.py` with promotion code `"PERCENT10"` shows a 10% discount line on the receipt

---

> 🏗️ *Factories centralise creation decisions. Builders separate construction from representation. Together they keep your use cases clean and your output flexible.*
