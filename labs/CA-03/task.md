# 🧪 Lab CA-03 — Use Cases: AddToBasket & Checkout

> 👤 **Individual Exercise** &nbsp;|&nbsp; 🗂️ Topic: Clean Architecture · Use Cases Layer &nbsp;|&nbsp; 📐 Artifacts: `use_cases/repositories.py` · `use_cases/add_to_basket_use_case.py` · `use_cases/checkout_use_case.py`

---

## 📖 Context

*"The center of your application is not the database. The center of your application is the use cases."* — Uncle Bob

Use cases contain the **application-specific business rules** of ShopFast. They orchestrate the flow of data to and from the entities and enforce the rules that are specific to this application — rules like "a basket must not be empty at checkout" or "a product must exist before it can be added".

A use case class has two defining characteristics:
1. It receives its dependencies (repositories, services) **via its constructor** — never by creating them itself.
2. It imports only from `entities/` and from other files in `use_cases/` — never from `gateways/` or `infrastructure/`.

In this lab you define the repository interfaces and write the two core use cases. The concrete repository implementations will follow in later labs.

---

## ✅ Your Tasks

### 🔌 Step 1 — Define the Repository Interfaces

Create `use_cases/repositories.py`. Repositories are abstract interfaces that live in the use cases layer. The use cases depend on these abstractions — never on the concrete implementations that will live in `infrastructure/`.

```python
from abc import ABC, abstractmethod
from entities.basket import Basket
from entities.product import Product


class BasketRepository(ABC):

    @abstractmethod
    def save(self, basket: Basket) -> None: ...

    @abstractmethod
    def find_by_id(self, basket_id: str) -> Basket | None: ...

    @abstractmethod
    def delete(self, basket_id: str) -> None: ...


class ProductRepository(ABC):

    @abstractmethod
    def find_by_id(self, product_id: str) -> Product | None: ...

    @abstractmethod
    def list_all(self) -> list[Product]: ...
```

> 💡 **Tip:** These ABCs live in `use_cases/` — not in `infrastructure/`. This is the dependency inversion: the inner layer defines the interface, the outer layer implements it. The arrow points inward.

---

### ➕ Step 2 — Write `AddToBasketUseCase`

Create `use_cases/add_to_basket_use_case.py`. This use case validates that the product exists, then adds it to the basket (creating a new basket if one does not exist for the given id).

```python
from entities.basket import Basket, BasketItem
from use_cases.repositories import BasketRepository, ProductRepository


class AddToBasketUseCase:

    def __init__(
        self,
        basket_repository: BasketRepository,
        product_repository: ProductRepository,
    ) -> None:
        self._basket_repo = basket_repository
        self._product_repo = product_repository

    def execute(self, basket_id: str, product_id: str, quantity: int) -> Basket:
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero")

        product = self._product_repo.find_by_id(product_id)
        if product is None:
            raise ValueError(f"Product '{product_id}' not found")

        basket = self._basket_repo.find_by_id(basket_id) or Basket(id=basket_id)
        basket.items.append(BasketItem(product=product, quantity=quantity))
        self._basket_repo.save(basket)
        return basket
```

> 💡 **Tip:** Notice that `execute` returns a raw `Basket` entity. This will feel wrong once you read the Crossing Boundaries slides — and a later Lab will fix it. For now, focus on the structure.

---

### 💳 Step 3 — Write `CheckoutUseCase` 

Create `use_cases/checkout_use_case.py`. Checkout validates the basket, calculates the total, and returns the completed basket. Order persistence and notifications will be added in later labs.

```python
from decimal import Decimal
from entities.basket import Basket
from use_cases.repositories import BasketRepository


class CheckoutUseCase:

    def __init__(self, basket_repository: BasketRepository) -> None:
        self._basket_repo = basket_repository

    def execute(self, basket_id: str) -> Basket:
        basket = self._basket_repo.find_by_id(basket_id)

        if basket is None:
            raise ValueError(f"Basket '{basket_id}' not found")
        if not basket.items:
            raise ValueError("Cannot check out an empty basket")

        return basket
```

---

### 🔍 Step 4 — Verify the Import Boundaries

Open each of the three files you created and check every import statement.

| File | Allowed imports |
|---|---|
| `use_cases/repositories.py` | `abc`, `entities.*` |
| `use_cases/add_to_basket_use_case.py` | `entities.*`, `use_cases.*` |
| `use_cases/checkout_use_case.py` | `entities.*`, `use_cases.*` |

If you find an import from `gateways` or `infrastructure`, remove it before continuing. The next labs depend on this boundary being clean.

---

## 📦 Deliverable

1. 📄 `use_cases/repositories.py` — `BasketRepository` and `ProductRepository` ABCs
2. 📄 `use_cases/add_to_basket_use_case.py` — `AddToBasketUseCase` with constructor injection
3. 📄 `use_cases/checkout_use_case.py` — `CheckoutUseCase` with constructor injection
4. ✅ No file in `use_cases/` imports from `gateways/` or `infrastructure/`

---

> ⚙️ *Use cases are the verbs of your system. They describe what ShopFast can do — independent of how it is triggered, how data is stored, and how results are displayed.*
