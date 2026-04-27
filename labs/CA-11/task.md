# 🧪 Lab CA-11 — Repository Pattern: Pluggable Persistence

> 👤 **Individual Exercise** &nbsp;|&nbsp; 🗂️ Topic: Architecture Patterns · Repository Pattern &nbsp;|&nbsp; 📐 Artifacts: `infrastructure/csv_basket_repository.py` · updated `main.py`

---

## 📖 Context

The Repository Pattern separates business logic from data storage. The use cases speak to an abstract interface (`BasketRepository`) and have no knowledge of how or where data is stored. The concrete storage mechanism lives in `infrastructure/` and can be swapped without touching any use case.

Right now ShopFast uses `InMemoryBasketRepository` — baskets vanish when the process exits. In this lab you add `CsvBasketRepository`, which reads and writes baskets to a `baskets.csv` file using only Python's standard library `csv` module.

The architecture does not change. Only a new class appears at the outermost ring.

---

## ✅ Your Tasks

### 📊 Step 1 — Draw the Dependency Diagram

Before writing any code, draw the current dependency diagram of ShopFast on paper. For each package, draw an arrow to every package it imports from. Use the dependency rule as your guide: arrows must always point inward.

Verify your diagram against these rules:

| Package | May only import from |
|---|---|
| `entities/` | standard library only |
| `use_cases/` | `entities/`, standard library |
| `gateways/` | `use_cases/`, standard library |
| `infrastructure/` | `entities/`, `use_cases/`, standard library |
| `main.py` | all four packages |

Keep this diagram. You will compare it to the updated diagram at the end of the lab.

---

### 💾 Step 2 — Implement `CsvBasketRepository`

Create `infrastructure/csv_basket_repository.py`. The repository stores one basket per CSV file named `basket_{id}.csv`. Each row is one basket item: `product_id, product_name, unit_price, category, quantity`.

```python
import csv
import os
from decimal import Decimal
from entities.product import Product
from entities.basket import Basket, BasketItem
from use_cases.repositories import BasketRepository


class CsvBasketRepository(BasketRepository):

    def __init__(self, data_dir: str = "data") -> None:
        self._dir = data_dir
        os.makedirs(self._dir, exist_ok=True)

    def _filepath(self, basket_id: str) -> str:
        return os.path.join(self._dir, f"basket_{basket_id}.csv")

    def save(self, basket: Basket) -> None:
        with open(self._filepath(basket.id), "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["product_id", "product_name", "unit_price", "category", "quantity"])
            for item in basket.items:
                writer.writerow([
                    item.product.id,
                    item.product.name,
                    str(item.product.unit_price),
                    item.product.category,
                    item.quantity,
                ])

    def find_by_id(self, basket_id: str) -> Basket | None:
        path = self._filepath(basket_id)
        if not os.path.exists(path):
            return None
        basket = Basket(id=basket_id)
        with open(path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                product = Product(
                    id=row["product_id"],
                    name=row["product_name"],
                    unit_price=Decimal(row["unit_price"]),
                    category=row["category"],
                )
                basket.items.append(BasketItem(product=product, quantity=int(row["quantity"])))
        return basket

    def delete(self, basket_id: str) -> None:
        path = self._filepath(basket_id)
        if os.path.exists(path):
            os.remove(path)
```

> 💡 **Tip:** `CsvBasketRepository` reconstructs `Product` objects from the CSV rows. This means the CSV is the source of truth for products inside a saved basket — not the product catalogue. This is intentional: a saved order must preserve the price at the time of purchase, even if the catalogue price changes later.

---

### 🔁 Step 3 — Swap in `main.py`

Open `main.py`. Replace the `InMemoryBasketRepository` instantiation with `CsvBasketRepository`. This is the only line that changes.

```python
# Before:
basket_repo = InMemoryBasketRepository()

# After:
basket_repo = CsvBasketRepository(data_dir="data")
```

---

### ▶️ Step 4 — Run and Inspect the CSV

Run `main.py`. After it completes, open the generated `data/basket_basket-1.csv` file and confirm it contains the correct rows. Then run `main.py` a second time — the basket will be re-loaded from the CSV file and the items will be doubled. This confirms persistence is working.

> 💡 **Tip:** The filename is `basket_{basket_id}.csv`, so basket id `"basket-1"` produces `basket_basket-1.csv`. If you do not want items to accumulate across runs, delete this file between executions, or start each run with a fresh basket id.

---

### 🔍 Step 5 — Verify the Diagram Did Not Change

Redraw the dependency diagram for the updated ShopFast. Compare it to the diagram from Step 1. The only difference must be one new class in `infrastructure/`. No arrows changed direction; no new cross-layer dependencies appeared.

---

## 📦 Deliverable

1. 📄 `infrastructure/csv_basket_repository.py` — `CsvBasketRepository` using the standard library `csv` module
2. 📄 `main.py` — `InMemoryBasketRepository` replaced with `CsvBasketRepository` (one line changed)
3. 📁 `data/basket_basket-1.csv` — generated after running `main.py`, containing the correct rows
4. ✅ No use case or gateway file was modified in this lab

---

> 🔌 *The Repository Pattern means your business logic never knows whether it is talking to memory, a CSV file, a database, or a cloud API. Infrastructure is a detail — and details belong at the edge.*
