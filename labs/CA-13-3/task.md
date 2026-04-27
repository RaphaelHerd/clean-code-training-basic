# 🧪 Lab CA-13-3 — Structural Patterns: ShopFast Facade

> 👤 **Individual Exercise** &nbsp;|&nbsp; 🗂️ Topic: Design Patterns · Facade &nbsp;|&nbsp; 📐 Artifacts: `gateways/shopfast_facade.py` · updated `main.py`

---

## 📖 Context

After Labs CA-12 and CA-13, ShopFast exposes its capabilities through two service protocols (`IProductService`, `ICheckoutService`), a controller, and a presenter. A caller that wants to perform a full shopping session — browse products, build a basket, apply a promotion, and check out — must know about and coordinate several objects: `BasketController`, `BasketPresenter`, `ProductService`, and `CheckoutService`.

The **Facade** pattern solves this by providing a single, simplified interface to a complex subsystem. A `ShopFastFacade` becomes the one entry point for any external consumer — a CLI runner, a test harness, or later a REST controller — without exposing the internals of how services, use cases, and presenters are wired together.

> *"Provide a unified interface to a set of interfaces in a subsystem. Façade defines a higher-level interface that makes the subsystem easier to use."*

The Facade does not add business logic. It delegates every call to the subsystem objects it wraps. Its only job is to reduce the number of objects a caller must hold references to.

---

## ✅ Your Tasks

### 🔍 Step 1 — Identify the Subsystem

Before writing code, map out what a caller currently needs to know in order to run a complete shopping session. Fill in this table:

| Action | Object currently needed | Layer |
|---|---|---|
| List all products | `ProductService` | `services/` |
| Add an item to a basket | `BasketController` | `gateways/` |
| Check out a basket | `BasketController` | `gateways/` |
| Format basket output | `BasketPresenter` | `gateways/` |
| Format receipt output | `BasketPresenter` | `gateways/` |

The goal of the Facade is to replace all five direct references with a **single** `ShopFastFacade` reference.

---

### 🏪 Step 2 — Write `ShopFastFacade`

Create `gateways/shopfast_facade.py`. The Facade wraps `IProductService`, `ICheckoutService`, and `BasketPresenter`. It exposes three high-level methods that map cleanly onto the customer journey.

```python
from use_cases.service_interfaces import IProductService, ICheckoutService
from use_cases.dto import AddToBasketRequest, CheckoutRequest
from gateways.basket_presenter import BasketPresenter
from entities.product import Product


class ShopFastFacade:

    def __init__(
        self,
        product_service: IProductService,
        checkout_service: ICheckoutService,
        presenter: BasketPresenter,
    ) -> None:
        self._products = product_service
        self._checkout = checkout_service
        self._presenter = presenter

    def list_products(self) -> list[Product]:
        return self._products.list_products()

    def add_item(self, basket_id: str, product_id: str, quantity: int) -> None:
        request = AddToBasketRequest(
            basket_id=basket_id,
            product_id=product_id,
            quantity=quantity,
        )
        response = self._checkout.add_to_basket(request)
        print(self._presenter.format_basket(response))

    def checkout(self, basket_id: str, promotion_code: str = "") -> None:
        request = CheckoutRequest(
            basket_id=basket_id,
            promotion_code=promotion_code,
        )
        response = self._checkout.checkout(request)
        print(self._presenter.format_receipt(response))
```

> 💡 **Tip:** The Facade lives in `gateways/` — it sits at the same level as the controller it replaces for the CLI scenario. It may import from `use_cases/` and `entities/`, but must never import from `infrastructure/`.

---

### 🔍 Step 3 — Verify No Business Logic Entered the Facade

Review `shopfast_facade.py` and confirm:

- Every method body is a delegation call — no arithmetic, no conditionals based on domain state.
- `add_item` and `checkout` both build a DTO, delegate to the service, and pass the response to the presenter. Nothing more.
- `list_products` returns the result from the service unchanged.

If you find a calculation or a domain rule inside the Facade, move it back to the appropriate use case or service.

---

### 🔌 Step 4 — Replace the Controller in `main.py`

Open `main.py`. Remove the `BasketController` instantiation and replace it with `ShopFastFacade`. Update the scenario block so all calls go through the facade.

```python
from gateways.shopfast_facade import ShopFastFacade

# Replace BasketController with ShopFastFacade
facade = ShopFastFacade(product_service, checkout_service, presenter)

# Scenario: browse → add → checkout
print("── Available Products ────────────────")
for product in facade.list_products():
    print(f"  {product.id}  {product.name:<30}  €{product.unit_price}")

print("\n── Adding items ──────────────────────")
facade.add_item("basket-1", "P001", 2)
facade.add_item("basket-1", "P002", 1)
facade.add_item("basket-1", "P004", 1)

print("\n── Checkout ──────────────────────────")
facade.checkout("basket-1", promotion_code="PERCENT10")
```

Run `main.py` and confirm the output includes the product list, the basket summary after each addition, and a receipt with a 10 % discount line.

---

### 🔎 Step 5 — Compare: Before and After

Draw or write a brief comparison of the object graph a caller must hold before and after introducing the Facade.

| | Before Facade | After Facade |
|---|---|---|
| References a caller holds | `BasketController`, `BasketPresenter`, `ProductService` | `ShopFastFacade` |
| Objects the caller constructs or imports | 3 | 1 |
| Business logic visible to caller | None (correctly delegated) | None (same) |
| Effort to swap presenter | Edit caller code | Edit Facade only |

> 💡 **Tip:** The Facade does not reduce the number of objects that *exist* — it reduces the number of objects a *caller must know about*. The subsystem complexity is hidden, not removed.

---

### 💬 Step 6 — Reflect

Discuss the following questions with your group:

- 🤔 The Facade hides `BasketController`. Does that make the controller redundant? When would you keep both?
- 🤔 If a REST API controller is added in a future lab, should it use the `ShopFastFacade` or the services directly? What are the trade-offs?
- 🤔 The Facade currently lives in `gateways/`. Would it make sense to move it to `services/`? What would change?

---

## 📦 Deliverable

1. 📄 `gateways/shopfast_facade.py` — `ShopFastFacade` wrapping `IProductService`, `ICheckoutService`, and `BasketPresenter`
2. 📄 `main.py` — updated to use `ShopFastFacade`; no direct `BasketController` reference remains in the scenario block
3. ✅ `python main.py` prints the product list, basket summaries, and a receipt with a discount line — with no other code changed

---

> 🪟 *The Facade pattern does not simplify the system — it simplifies access to it. The complexity still exists; it is just no longer your caller's problem.*
