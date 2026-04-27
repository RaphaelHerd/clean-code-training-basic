# 🧪 Lab CA-04 — Crossing Boundaries: Data Transfer Objects

> 👤 **Individual Exercise** &nbsp;|&nbsp; 🗂️ Topic: Clean Architecture · Crossing Boundaries &nbsp;|&nbsp; 📐 Artifacts: `use_cases/dto.py` · updated use cases

---

## 📖 Context

At the end of the previous lab, both use cases return a raw `Basket` entity. This violates a core Clean Architecture rule: **only simple data structures may cross layer boundaries**.

Why does this matter? If the gateway layer receives a `Basket` entity and starts calling methods on it, it becomes coupled to the domain model. Changing the `Basket` class would then require changes in the gateway. The architecture becomes rigid — exactly the problem ShopFast was designed to avoid.

The solution is the **Data Transfer Object (DTO)**: a plain dataclass with no behaviour that carries only the data the receiving layer needs. The use case maps its internal entity to a DTO before returning. The outer world never sees a raw `Basket`.

---

## ✅ Your Tasks

### 📦 Step 1 — Write the Four DTO Dataclasses

Create `use_cases/dto.py`. Define two request DTOs (what the use case receives) and two response DTOs (what it returns). Keep them as plain `@dataclass` classes — no methods, no business logic.

```python
from dataclasses import dataclass, field
from decimal import Decimal


@dataclass
class AddToBasketRequest:
    basket_id: str
    product_id: str
    quantity: int


@dataclass
class AddToBasketResponse:
    basket_id: str
    item_count: int
    total_price: Decimal
    receipt_lines: list[str] = field(default_factory=list)


@dataclass
class CheckoutRequest:
    basket_id: str


@dataclass
class CheckoutResponse:
    basket_id: str
    item_count: int
    total_price: Decimal
    receipt_lines: list[str] = field(default_factory=list)
```

> 💡 **Tip:** DTOs live in `use_cases/` — not in `gateways/`. The use case defines what shape its output takes. The gateway consumes it but does not define it.

---

### ✏️ Step 2 — Refactor `AddToBasketUseCase`

Open `use_cases/add_to_basket_use_case.py`. Replace the `execute` signature so it accepts an `AddToBasketRequest` and returns an `AddToBasketResponse`. Map the `Basket` entity to the response DTO before returning — the entity must not leave the use case.

```python
from use_cases.dto import AddToBasketRequest, AddToBasketResponse

class AddToBasketUseCase:
    # ... constructor unchanged ...

    def execute(self, request: AddToBasketRequest) -> AddToBasketResponse:
        if request.quantity <= 0:
            raise ValueError("Quantity must be greater than zero")

        product = self._product_repo.find_by_id(request.product_id)
        if product is None:
            raise ValueError(f"Product '{request.product_id}' not found")

        basket = self._basket_repo.find_by_id(request.basket_id) or Basket(id=request.basket_id)
        basket.items.append(BasketItem(product=product, quantity=request.quantity))
        self._basket_repo.save(basket)

        return AddToBasketResponse(
            basket_id=basket.id,
            item_count=len(basket.items),
            total_price=basket.total_price,
            receipt_lines=[
                f"{item.product.name} x{item.quantity}  €{item.subtotal:.2f}"
                for item in basket.items
            ],
        )
```

---

### ✏️ Step 3 — Refactor `CheckoutUseCase`

Open `use_cases/checkout_use_case.py`. Apply the same transformation: accept a `CheckoutRequest`, return a `CheckoutResponse`.

```python
from use_cases.dto import CheckoutRequest, CheckoutResponse

class CheckoutUseCase:
    # ... constructor unchanged ...

    def execute(self, request: CheckoutRequest) -> CheckoutResponse:
        basket = self._basket_repo.find_by_id(request.basket_id)

        if basket is None:
            raise ValueError(f"Basket '{request.basket_id}' not found")
        if not basket.items:
            raise ValueError("Cannot check out an empty basket")

        return CheckoutResponse(
            basket_id=basket.id,
            item_count=len(basket.items),
            total_price=basket.total_price,
            receipt_lines=[
                f"{item.product.name} x{item.quantity}  €{item.subtotal:.2f}"
                for item in basket.items
            ],
        )
```

---

### 🔍 Step 4 — Check That No Entity Escapes

Inspect the return types of both use cases. Confirm that:

- `AddToBasketUseCase.execute` returns `AddToBasketResponse` — not `Basket`
- `CheckoutUseCase.execute` returns `CheckoutResponse` — not `Basket`
- Neither `Basket` nor `BasketItem` nor `Product` appear in any return type annotation in the two use case files

Any caller of these use cases from this point forward will only ever see DTOs.

> 💡 **Tip:** This constraint also protects you from lazy shortcuts later. If a gateway layer developer wants to add a field to the receipt, they must go through the DTO — not reach into the entity directly. The seam between layers stays clean.

---

## 📦 Deliverable

1. 📄 `use_cases/dto.py` — four dataclasses: `AddToBasketRequest`, `AddToBasketResponse`, `CheckoutRequest`, `CheckoutResponse`
2. 📄 `use_cases/add_to_basket_use_case.py` — updated to accept `AddToBasketRequest` and return `AddToBasketResponse`
3. 📄 `use_cases/checkout_use_case.py` — updated to accept `CheckoutRequest` and return `CheckoutResponse`
4. ✅ No `Basket`, `BasketItem`, or `Product` object is returned from any use case method

---

> 🔀 *DTOs are the handshake between layers. They let each layer evolve independently — the domain model can change without breaking the gateway, and the gateway can change without touching the domain.*
