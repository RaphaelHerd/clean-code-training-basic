# 🧪 Lab CA-05 — Gateways: Controller & Presenter

> 👤 **Individual Exercise** &nbsp;|&nbsp; 🗂️ Topic: Clean Architecture · Gateways Layer &nbsp;|&nbsp; 📐 Artifacts: `gateways/basket_controller.py` · `gateways/basket_presenter.py`

---

## 📖 Context

The gateways layer is the bridge between the outside world and the use cases. It contains **controllers** (which translate external input into use case requests) and **presenters** (which translate use case responses into displayable output).

Two rules govern everything in this layer:
1. **No business logic.** The controller does not calculate prices. The presenter does not validate quantities. Those decisions belong to use cases and entities.
2. **No entity imports.** The gateway communicates with use cases exclusively through DTOs — the `AddToBasketRequest`, `AddToBasketResponse`, `CheckoutRequest`, and `CheckoutResponse` from previous labs.

In this lab you build the first user-facing interface for ShopFast.

---

## ✅ Your Tasks

### 🕹️ Step 1 — Write `BasketController`

Create `gateways/basket_controller.py`. The controller receives raw inputs (the kind that could come from a CLI, a web form, or a test), constructs the appropriate DTO, calls the use case, and forwards the response to the presenter.

```python
from use_cases.add_to_basket_use_case import AddToBasketUseCase
from use_cases.checkout_use_case import CheckoutUseCase
from use_cases.dto import AddToBasketRequest, CheckoutRequest
from gateways.basket_presenter import BasketPresenter


class BasketController:

    def __init__(
        self,
        add_use_case: AddToBasketUseCase,
        checkout_use_case: CheckoutUseCase,
        presenter: BasketPresenter,
    ) -> None:
        self._add = add_use_case
        self._checkout = checkout_use_case
        self._presenter = presenter

    def add_item(self, basket_id: str, product_id: str, quantity: int) -> None:
        request = AddToBasketRequest(
            basket_id=basket_id,
            product_id=product_id,
            quantity=quantity,
        )
        response = self._add.execute(request)
        print(self._presenter.format_basket(response))

    def checkout(self, basket_id: str) -> None:
        request = CheckoutRequest(basket_id=basket_id)
        response = self._checkout.execute(request)
        print(self._presenter.format_receipt(response))
```

> 💡 **Tip:** The controller calls `print()` directly here because ShopFast is a CLI application for now. When a REST API is added in Lab CA-17, only the controller changes — the use cases and presenter stay untouched.

---

### 🖨️ Step 2 — Write `BasketPresenter`

Create `gateways/basket_presenter.py`. The presenter takes a response DTO and returns a formatted string. It knows nothing about the domain — it only formats data it receives.

```python
from use_cases.dto import AddToBasketResponse, CheckoutResponse


class BasketPresenter:

    def format_basket(self, response: AddToBasketResponse) -> str:
        lines = ["=== Current Basket ==="]
        lines.extend(response.receipt_lines)
        lines.append(f"──────────────────────")
        lines.append(f"Total:  €{response.total_price:.2f}  ({response.item_count} items)")
        return "\n".join(lines)

    def format_receipt(self, response: CheckoutResponse) -> str:
        lines = ["=== ALDI ShopFast Receipt ==="]
        lines.extend(response.receipt_lines)
        lines.append(f"──────────────────────────")
        lines.append(f"TOTAL:  €{response.total_price:.2f}")
        lines.append("Thank you for shopping at ALDI!")
        return "\n".join(lines)
```

---

### 🔍 Step 3 — Verify No Business Logic Crossed the Boundary

Review both files and confirm:

- `BasketController` contains **no arithmetic** and **no validation** beyond forwarding the call — every check (`quantity > 0`, product exists) lives in the use case.
- `BasketPresenter` contains **no conditionals based on business state** — it formats whatever the DTO contains, unconditionally.
- Neither file imports from `entities/` or `infrastructure/`.

| File | Allowed imports |
|---|---|
| `gateways/basket_controller.py` | `use_cases.*` |
| `gateways/basket_presenter.py` | `use_cases.dto` |

---

## 📦 Deliverable

1. 📄 `gateways/basket_controller.py` — `BasketController` with `add_item` and `checkout` methods
2. 📄 `gateways/basket_presenter.py` — `BasketPresenter` with `format_basket` and `format_receipt` methods
3. ✅ No business logic in either file; no imports from `entities/` or `infrastructure/`

---

> 🌐 *The gateway layer is the system's face — it can change its look entirely (CLI today, REST tomorrow) without the business logic underneath noticing a thing.*
