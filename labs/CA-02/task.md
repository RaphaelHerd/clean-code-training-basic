# 🧪 Lab CA-02 — Entities: Product, BasketItem & Basket

> 👤 **Individual Exercise** &nbsp;|&nbsp; 🗂️ Topic: Clean Architecture · Entities Layer &nbsp;|&nbsp; 📐 Artifacts: `entities/product.py` · `entities/basket.py`

---

## 📖 Context

In Clean Architecture the entities layer is the innermost ring — the most stable code in the system. Entities represent the domain model and encode the **Critical Business Rules** that would exist regardless of whether ShopFast is a web app, a CLI tool, or a paper form.

An entity has one strict rule: it must have **zero knowledge of any outer layer**. No database imports, no framework imports, no I/O of any kind. A `Product` object must be constructable in a Python REPL with nothing but the standard library available.

In this lab you bring the ShopFast domain to life. Everything built in the remaining 15 labs will rest on these three classes.

---

## ✅ Your Tasks

### 🏷️ Step 1 — Write the `Product` Dataclass

Create the file `entities/product.py`. A `Product` represents a grocery item that ALDI sells. Use Python's `dataclass` decorator and `Decimal` for the price to avoid floating-point rounding errors.

```python
from dataclasses import dataclass
from decimal import Decimal


@dataclass
class Product:
    id: str
    name: str
    unit_price: Decimal
    category: str
```

> 💡 **Tip:** Always use `Decimal` for money. `float` cannot represent `0.10` exactly in binary, which leads to receipt totals like `€12.300000000000001`. ALDI customers will notice.

---

### 🛒 Step 2 — Write `BasketItem` and `Basket`

Create the file `entities/basket.py`. A `BasketItem` links a `Product` to the quantity the customer has chosen. A `Basket` holds a list of items and knows its own total price.

```python
from dataclasses import dataclass, field
from decimal import Decimal
from entities.product import Product


@dataclass
class BasketItem:
    product: Product
    quantity: int

    @property
    def subtotal(self) -> Decimal:
        return self.product.unit_price * self.quantity


@dataclass
class Basket:
    id: str
    items: list[BasketItem] = field(default_factory=list)

    @property
    def total_price(self) -> Decimal:
        return sum((item.subtotal for item in self.items), Decimal("0"))
```

Note the `field(default_factory=list)` on `items`. Without it, all `Basket` instances would **share the same list** — a classic Python dataclass pitfall.

> 💡 **Tip:** `total_price` uses `sum(..., Decimal("0"))` as the start value. If the basket is empty, `sum([])` returns the integer `0`, not `Decimal("0")`. Downstream code expecting a `Decimal` would silently break.

---

### 🔍 Step 3 — Verify the Dependency Rule

Open a Python (Read-Eval-Print Loop) REPL from your project root and confirm the entities are importable with no side effects:

```python
from decimal import Decimal
from entities.product import Product
from entities.basket import Basket, BasketItem

milk = Product(id="P001", name="ALDI Whole Milk 1L", unit_price=Decimal("0.89"), category="Dairy")
bread = Product(id="P002", name="ALDI Sourdough Bread", unit_price=Decimal("1.49"), category="Bakery")

basket = Basket(id="basket-1")
basket.items.append(BasketItem(product=milk, quantity=2))
basket.items.append(BasketItem(product=bread, quantity=1))

print(basket.total_price)  # Expected: 3.27
```

Then inspect the imports in both files. Neither `entities/product.py` nor `entities/basket.py` may contain any import from `use_cases`, `gateways`, or `infrastructure`.

---

## 📦 Deliverable

1. 📄 `entities/product.py` — `Product` dataclass with `id`, `name`, `unit_price`, `category`
2. 📄 `entities/basket.py` — `BasketItem` with `subtotal` property, `Basket` with `total_price` property
3. ✅ Both files import only from the standard library and from each other — no outer layers referenced

---

> 🏛️ *Entities are the heart of the system. Every use case, every controller, every API response will ultimately be about these three objects — keep them pure.*
