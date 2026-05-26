# 🧪 Lab CA-12 — SOA: Service Contracts with Python Protocols

> 👤 **Individual Exercise** &nbsp;|&nbsp; 🗂️ Topic: Architecture Patterns · Service-Oriented Architecture &nbsp;|&nbsp; 📐 Artifacts: `use_cases/service_interfaces.py` · `services/product_service.py` · `services/checkout_service.py` · updated `gateways/basket_controller.py`

---

## 📖 Context

Service-Oriented Architecture (SOA) organises a system around **services** — independent units that expose a named, typed contract to their consumers. The consumer depends on the contract (an interface), not on the concrete implementation.

ShopFast currently has two logical capabilities: managing the product catalogue and processing checkout. Both live inside use cases and repositories, but there is no formal boundary between them. Adding a second controller, a scheduled job, or a REST endpoint would require knowledge of the internal structure.

In this lab you formalise the boundary by introducing two service Protocols and two concrete service classes. The `BasketController` will only ever interact with `ICheckoutService` — it will never import a use case directly again.

---

## ✅ Your Tasks

### 📋 Step 1 — Define the Service Protocols

Create `use_cases/service_interfaces.py`. Define two Protocols: one for product operations and one for checkout operations. Protocols use Python's structural typing — a class satisfies the contract if it implements the required methods, with no explicit inheritance needed.

```python
from typing import Protocol
from use_cases.dto import (
    AddToBasketRequest, AddToBasketResponse,
    CheckoutRequest, CheckoutResponse,
    PricingBreakdownRequest, PricingBreakdownResponse,
)
from entities.product import Product


class IProductService(Protocol):
    def get_product(self, product_id: str) -> Product | None: ...
    def list_products(self) -> list[Product]: ...


class ICheckoutService(Protocol):
    def add_to_basket(self, request: AddToBasketRequest) -> AddToBasketResponse: ...
    def checkout(self, request: CheckoutRequest) -> CheckoutResponse: ...
    def get_pricing_breakdown(
        self,
        request: PricingBreakdownRequest,
    ) -> PricingBreakdownResponse: ...
```

> 💡 **Tip:** Protocols are contracts about *shape*, not *inheritance*. `ProductService` does not need to declare `class ProductService(IProductService)` — it just needs to have the right methods with the right signatures. This makes them ideal for defining service boundaries between teams.

---

### 🛒 Step 2 — Create `ProductService`

Create a `services/` package (add an `__init__.py`) and then `services/product_service.py`. This service delegates to `ProductRepository`.

```python
from entities.product import Product
from use_cases.repositories import ProductRepository


class ProductService:

    def __init__(self, product_repository: ProductRepository) -> None:
        self._repo = product_repository

    def get_product(self, product_id: str) -> Product | None:
        return self._repo.find_by_id(product_id)

    def list_products(self) -> list[Product]:
        return self._repo.list_all()
```

---

### 💳 Step 3 — Create `CheckoutService`

Create `services/checkout_service.py`. This service wraps the checkout-related use cases by using their DTOs and exposes them behind the `ICheckoutService` contract.

```python
from use_cases.add_to_basket_use_case import AddToBasketUseCase
from use_cases.checkout_use_case import CheckoutUseCase
from use_cases.dto import (
    AddToBasketRequest, AddToBasketResponse,
    CheckoutRequest, CheckoutResponse,
    PricingBreakdownRequest, PricingBreakdownResponse,
)
from use_cases.pricing_breakdown_use_case import PricingBreakdownUseCase


class CheckoutService:

    def __init__(
        self,
        add_use_case: AddToBasketUseCase,
        checkout_use_case: CheckoutUseCase,
        pricing_breakdown_use_case: PricingBreakdownUseCase,
    ) -> None:
        self._add = add_use_case
        self._checkout = checkout_use_case
        self._pricing_breakdown = pricing_breakdown_use_case

    def add_to_basket(self, request: AddToBasketRequest) -> AddToBasketResponse:
        return self._add.execute(request)

    def checkout(self, request: CheckoutRequest) -> CheckoutResponse:
        return self._checkout.execute(request)

    def get_pricing_breakdown(
        self,
        request: PricingBreakdownRequest,
    ) -> PricingBreakdownResponse:
        return self._pricing_breakdown.execute(request)
```

---

### ✏️ Step 4 — Update `BasketController`

Open `gateways/basket_controller.py`. Replace the direct use case imports with `ICheckoutService`. The controller no longer knows which use cases exist — it only knows the checkout contract.

```python
from use_cases.service_interfaces import ICheckoutService
from use_cases.dto import AddToBasketRequest, CheckoutRequest, PricingBreakdownRequest
from gateways.basket_presenter import BasketPresenter
from gateways.pricing_presenter import PricingPresenter


class BasketController:

    def __init__(
        self,
        checkout_service: ICheckoutService,
        presenter: BasketPresenter,
        pricing_presenter: PricingPresenter,
    ) -> None:
        self._service = checkout_service
        self._presenter = presenter
        self._pricing_presenter = pricing_presenter

    def add_item(self, basket_id: str, product_id: str, quantity: int) -> None:
        request = AddToBasketRequest(basket_id=basket_id, product_id=product_id, quantity=quantity)
        response = self._service.add_to_basket(request)
        print(self._presenter.format_basket(response))

    def checkout(self, basket_id: str) -> None:
        request = CheckoutRequest(basket_id=basket_id)
        response = self._service.checkout(request)
        print(self._presenter.format_receipt(response))

    def get_pricing_breakdown(self, basket_id: str, discount_code: str = "") -> None:
        request = PricingBreakdownRequest(
            basket_id=basket_id,
            discount_code=discount_code,
        )
        response = self._service.get_pricing_breakdown(request)
        print(self._pricing_presenter.format_summary(response))
```

---

### 🔌 Step 5 — Update `main.py`

Instantiate both services and wire them into the controller. The use cases are now internal to the services — `main.py` creates them but the controller never sees them.

```python
from services.product_service import ProductService
from services.checkout_service import CheckoutService
from use_cases.pricing_breakdown_use_case import PricingBreakdownUseCase
from gateways.pricing_presenter import PricingPresenter

pricing_breakdown_use_case = PricingBreakdownUseCase(basket_repo, pricing_service)
product_service = ProductService(product_repo)
checkout_service = CheckoutService(
    add_use_case,
    checkout_use_case,
    pricing_breakdown_use_case,
)

pricing_presenter = PricingPresenter()
controller = BasketController(checkout_service, presenter, pricing_presenter)
```

Run `main.py` and confirm the output is unchanged.

---

## 📦 Deliverable

1. 📄 `use_cases/service_interfaces.py` — `IProductService` and `ICheckoutService` Protocols
2. 📄 `services/product_service.py` — `ProductService` satisfying `IProductService`
3. 📄 `services/checkout_service.py` — `CheckoutService` satisfying `ICheckoutService`
4. 📄 `gateways/basket_controller.py` — updated to depend on `ICheckoutService` only
5. ✅ `BasketController` imports no use case class directly; `python main.py` output is unchanged

---

> 🤝 *A service contract is a promise between teams. When the checkout team and the catalogue team agree on an interface, they can develop independently — without reading each other's code.*
