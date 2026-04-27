# 🧪 Lab CA-06 — Main Component: Wiring All Layers

> 👤 **Individual Exercise** &nbsp;|&nbsp; 🗂️ Topic: Clean Architecture · Main Component · Infrastructure Layer &nbsp;|&nbsp; 📐 Artifacts: `infrastructure/in_memory_product_repository.py` · `infrastructure/in_memory_basket_repository.py` · `main.py`

---

## 📖 Context

Every Clean Architecture application has a **Main Component** — the single place where all the layers are assembled and the dependency graph is wired together. It is the outermost point of the system, the only place that is allowed to import from every layer simultaneously.

Before `main.py` can wire anything, the outer layer needs concrete implementations of the repository interfaces defined in previous labs. These go in `infrastructure/` — the layer that contains all I/O, storage, and third-party glue code. In this lab you write two in-memory repositories as a starting point.

After this lab, ShopFast will run end-to-end for the first time.

---

## ✅ Your Tasks

### 🗄️ Step 1 — Write `InMemoryProductRepository`

Create `infrastructure/in_memory_product_repository.py`. Pre-seed it with five real ALDI products so the application has data to work with from the start.

```python
from decimal import Decimal
from entities.product import Product
from use_cases.repositories import ProductRepository


class InMemoryProductRepository(ProductRepository):

    def __init__(self) -> None:
        self._products: dict[str, Product] = {
            p.id: p for p in [
                Product("P001", "ALDI Whole Milk 1L",     Decimal("0.89"), "Dairy"),
                Product("P002", "ALDI Sourdough Bread",   Decimal("1.49"), "Bakery"),
                Product("P003", "ALDI Orange Juice 1L",   Decimal("1.19"), "Beverages"),
                Product("P004", "ALDI Cheddar 400g",      Decimal("2.29"), "Dairy"),
                Product("P005", "ALDI Frozen Peas 900g",  Decimal("1.09"), "Frozen"),
            ]
        }

    def find_by_id(self, product_id: str) -> Product | None:
        return self._products.get(product_id)

    def list_all(self) -> list[Product]:
        return list(self._products.values())
```

---

### 🗄️ Step 2 — Write `InMemoryBasketRepository`

Create `infrastructure/in_memory_basket_repository.py`. Baskets are stored in a plain dictionary keyed by basket id.

```python
from entities.basket import Basket
from use_cases.repositories import BasketRepository


class InMemoryBasketRepository(BasketRepository):

    def __init__(self) -> None:
        self._baskets: dict[str, Basket] = {}

    def save(self, basket: Basket) -> None:
        self._baskets[basket.id] = basket

    def find_by_id(self, basket_id: str) -> Basket | None:
        return self._baskets.get(basket_id)

    def delete(self, basket_id: str) -> None:
        self._baskets.pop(basket_id, None)
```

---

### 🔌 Step 3 — Wire Everything in `main.py`

Open `main.py`. Replace the placeholder `print` statement with the full assembly: instantiate repositories, inject them into use cases, inject use cases into the controller, then run a complete add-items → checkout scenario.

```python
from infrastructure.in_memory_product_repository import InMemoryProductRepository
from infrastructure.in_memory_basket_repository import InMemoryBasketRepository
from use_cases.add_to_basket_use_case import AddToBasketUseCase
from use_cases.checkout_use_case import CheckoutUseCase
from gateways.basket_presenter import BasketPresenter
from gateways.basket_controller import BasketController


def main() -> None:
    # Infrastructure
    product_repo = InMemoryProductRepository()
    basket_repo = InMemoryBasketRepository()

    # Use cases — dependencies injected, no concrete class created inside them
    add_use_case = AddToBasketUseCase(basket_repo, product_repo)
    checkout_use_case = CheckoutUseCase(basket_repo)

    # Gateways
    presenter = BasketPresenter()
    controller = BasketController(add_use_case, checkout_use_case, presenter)

    # Scenario: a customer builds and checks out a basket
    print("── Adding items ──────────────────────")
    controller.add_item("basket-1", "P001", 2)   # 2× Whole Milk
    controller.add_item("basket-1", "P002", 1)   # 1× Sourdough Bread
    controller.add_item("basket-1", "P004", 1)   # 1× Cheddar

    print("\n── Checkout ──────────────────────────")
    controller.checkout("basket-1")


if __name__ == "__main__":
    main()
```

---

### ▶️ Step 4 — Run the Application

Execute `main.py` from the project root:

```bash
python main.py
```

Expected output (prices may vary slightly if you used different products):

```
── Adding items ──────────────────────
=== Current Basket ===
ALDI Whole Milk 1L x2  €1.78
──────────────────────
Total:  €1.78  (1 items)
...

── Checkout ──────────────────────────
=== ALDI ShopFast Receipt ===
ALDI Whole Milk 1L x2  €1.78
ALDI Sourdough Bread x1  €1.49
ALDI Cheddar 400g x1  €2.29
──────────────────────────
TOTAL:  €5.56
Thank you for shopping at ALDI!
```

If you see errors, check that every `__init__.py` exists and that no inner layer file imports from an outer one.

> 💡 **Tip:** `main.py` is the only file in the project that imports from all four layers. If you ever find yourself importing infrastructure from a use case — stop. That is the most common Clean Architecture violation, and it always starts as "just this once".

---

## 📦 Deliverable

1. 📄 `infrastructure/in_memory_product_repository.py` — `InMemoryProductRepository` with five ALDI products pre-seeded
2. 📄 `infrastructure/in_memory_basket_repository.py` — `InMemoryBasketRepository` backed by a dictionary
3. 📄 `main.py` — full wiring of all four layers, running an add-items → checkout scenario end-to-end
4. ✅ `python main.py` runs without errors and prints a formatted receipt

---

> 🚀 *ShopFast is alive. From this point forward every lab adds to, refines, or extends the running system — you will never start from scratch again.*
