# 🧪 Lab CA-13-2 — Structural Patterns: Promotion Bundle Composite

> 👤 **Individual Exercise** &nbsp;|&nbsp; 🗂️ Topic: Design Patterns · Composite &nbsp;|&nbsp; 📐 Artifacts: updated `entities/promotions.py` · updated `use_cases/promotion_factory.py` · updated `main.py`

---

## 📖 Context

ShopFast currently supports three single-discount promotions: `PercentageOffPromotion`, `BuyOneGetOneFreePromotion`, and `FreeDeliveryPromotion`. Each is applied individually at checkout using a promotion code. ALDI's marketing team now wants to introduce **bundle promotions** — combinations of existing discounts that are applied together under a single code, such as a "Weekend Special" that gives 10 % off *and* free delivery simultaneously.

The naive solution is to write a `WeekendSpecialPromotion` class that hard-codes both discounts. But that means every new bundle requires a new class — and `CheckoutUseCase` always calls `promotion.apply(subtotal)`, with no knowledge of what is inside.

The **Composite** pattern solves this exactly. The `Promotion` ABC that already exists in `entities/promotions.py` is the **Component** interface. The existing single-discount classes are **Leaves**. A new `PromotionBundle` class is the **Composite**: it holds a list of `Promotion` objects and its `apply()` method sums up the discounts from all of them. The client — `CheckoutUseCase` — calls `promotion.apply(subtotal)` and never knows whether it is talking to a single promotion or a bundle of ten.

> *"Compose objects into tree structures to represent part-whole hierarchies. Composite lets clients treat individual objects and compositions of objects uniformly."*

---

## 🗂️ Participants

| Participant | ShopFast role |
|---|---|
| **Component** | `Promotion` ABC — defines `description` and `apply(subtotal)` for both leaves and composites |
| **Leaf** | `PercentageOffPromotion`, `BuyOneGetOneFreePromotion`, `FreeDeliveryPromotion` — single discount rules |
| **Composite** | `PromotionBundle` — holds a list of `Promotion` objects; `apply()` sums all their discounts |
| **Client** | `CheckoutUseCase` — calls `promotion.apply(subtotal)` without knowing the concrete type |

---

## ✅ Your Tasks

### 🔍 Step 1 — Identify the Structure Already in Place

Open `entities/promotions.py` from Lab CA-13. The `Promotion` ABC already defines the Component interface. Confirm that both abstract members are present:

```python
class Promotion(ABC):

    @property
    @abstractmethod
    def description(self) -> str: ...

    @abstractmethod
    def apply(self, subtotal: Decimal) -> Decimal: ...
```

The Leaf classes (`PercentageOffPromotion`, `BuyOneGetOneFreePromotion`, `FreeDeliveryPromotion`) already implement this interface. No changes to the leaves are needed — the Composite pattern works by extending the existing hierarchy, not modifying it.

---

### 🌿 Step 2 — Add `PromotionBundle` to `entities/promotions.py`

Open `entities/promotions.py` and add the `PromotionBundle` class at the bottom of the file. It implements `Promotion` by delegating to every child it contains.

```python
class PromotionBundle(Promotion):
    """Composite promotion: applies all contained promotions and sums their discounts."""

    def __init__(self, promotions: list[Promotion], label: str) -> None:
        self._promotions = promotions
        self._label = label

    @property
    def description(self) -> str:
        return self._label

    def apply(self, subtotal: Decimal) -> Decimal:
        return sum(
            (p.apply(subtotal) for p in self._promotions),
            Decimal("0"),
        )
```

Two details worth noting:

- `apply` passes the *same original subtotal* to every child promotion. Each child calculates its discount independently based on the pre-discount total. This is the standard behaviour for an additive bundle. If you wanted promotions to chain (each applying to the already-discounted total), you would accumulate the result — a deliberate design choice to discuss with the team.
- `sum(..., Decimal("0"))` follows the same pattern used in `Basket.total_price` — the start value prevents `sum([])` from returning the integer `0` instead of `Decimal("0")`.

> 💡 **Tip:** `PromotionBundle` lives in `entities/` because it is a pure domain concept with no infrastructure dependency. It contains only `Promotion` objects and `Decimal` arithmetic — exactly what belongs in the innermost layer.

---

### 🏭 Step 3 — Register Bundle Codes in `PromotionFactory`

Open `use_cases/promotion_factory.py`. Add bundle codes that compose existing leaf promotions. The factory is the only place that knows which concrete promotions form a bundle — `CheckoutUseCase` receives a fully assembled `Promotion` and never inspects its internals.

```python
from entities.promotions import (
    Promotion, PercentageOffPromotion,
    BuyOneGetOneFreePromotion, FreeDeliveryPromotion,
    PromotionBundle,
)

class PromotionFactory:

    def create(self, code: str) -> Promotion:
        promotions: dict[str, Promotion] = {
            # Leaf promotions (unchanged)
            "PERCENT10":   PercentageOffPromotion(Decimal("0.10"), "10% Off"),
            "PERCENT20":   PercentageOffPromotion(Decimal("0.20"), "20% Off"),
            "BOGO":        BuyOneGetOneFreePromotion(),
            "FREEDEL":     FreeDeliveryPromotion(),
            # Bundle promotions (Composite)
            "WEEKEND":     PromotionBundle(
                               promotions=[
                                   PercentageOffPromotion(Decimal("0.10"), "10% Off"),
                                   FreeDeliveryPromotion(),
                               ],
                               label="Weekend Special (10% Off + Free Delivery)",
                           ),
            "STAFFWEEKLY": PromotionBundle(
                               promotions=[
                                   PercentageOffPromotion(Decimal("0.20"), "20% Off"),
                                   FreeDeliveryPromotion(),
                               ],
                               label="Staff Weekly Deal (20% Off + Free Delivery)",
                           ),
        }
        if code not in promotions:
            raise ValueError(f"Unknown promotion code: '{code}'")
        return promotions[code]
```

Adding a new bundle in the future means adding one entry to this dictionary. `CheckoutUseCase` and `BasketPresenter` require no changes.

---

### ✅ Step 4 — Verify Uniform Treatment in `CheckoutUseCase`

Open `use_cases/checkout_use_case.py`. Find the lines that apply the promotion:

```python
if request.promotion_code:
    promotion = self._promo_factory.create(request.promotion_code)
    discount = promotion.apply(subtotal)
    promo_description = promotion.description
```

Confirm that this code is identical whether the promotion is a Leaf or a Composite. Neither `isinstance` checks nor `if type(promotion) == PromotionBundle` conditions appear here. The use case is completely unaware of the internal structure — this is the central claim of the Composite pattern.

---

### ▶️ Step 5 — Run with a Bundle Code

Open `main.py`. Change the promotion code in the checkout call to `"WEEKEND"` and run the application:

```python
facade.checkout("basket-1", promotion_code="WEEKEND")
```

Expected receipt (prices will vary by basket contents):

```
=== ALDI ShopFast Receipt ===
ALDI Whole Milk 1L x2  €1.78
ALDI Sourdough Bread x1  €1.49
ALDI Cheddar 400g x1  €2.29
──────────────────────────
  Weekend Special (10% Off + Free Delivery):  -€2.55
TOTAL:  €3.01
Thank you for shopping at ALDI!
```

The discount line shows the bundle label. The total reflects both the percentage discount and the delivery charge reduction combined — applied by the single `promotion.apply(subtotal)` call inside the use case.

---

### 🔎 Step 6 — Draw the Object Tree

For the `"WEEKEND"` bundle, draw the Composite object tree on paper:

```
PromotionBundle  ("Weekend Special")
├── PercentageOffPromotion  (rate=0.10)
└── FreeDeliveryPromotion
```

Then draw the tree for a single leaf promotion such as `"PERCENT10"`:

```
PercentageOffPromotion  (rate=0.10)
```

Both trees respond identically to `promotion.apply(subtotal)`. From `CheckoutUseCase`'s perspective, the two diagrams above are indistinguishable — the Composite pattern's core promise.

---

### 💬 Step 7 — Reflect

Discuss the following questions with your group:

- 🤔 The current `apply()` implementation passes the *original* subtotal to every child. What would change if promotions chained instead — each receiving the already-discounted total from the previous one? When would chaining be the better choice?
- 🤔 `PromotionBundle` can contain other `PromotionBundle` objects, creating a tree of arbitrary depth. Can you think of an ALDI promotion scenario that would require a nested bundle?
- 🤔 The `description` property on `PromotionBundle` returns a single label set at construction time. An alternative would be to build the description dynamically from the children's descriptions. What are the trade-offs of each approach?

---

## 📦 Deliverable

1. 📄 `entities/promotions.py` — `PromotionBundle` added; existing leaf classes unchanged
2. 📄 `use_cases/promotion_factory.py` — `"WEEKEND"` and `"STAFFWEEKLY"` bundle codes registered
3. 📄 `main.py` — checkout called with `promotion_code="WEEKEND"`
4. ✅ `python main.py` prints a receipt with a single discount line reflecting the combined bundle discount
5. ✅ `use_cases/checkout_use_case.py` was not modified in this lab

---

> 🌳 *The Composite pattern lets you build trees of objects that all speak the same language. The client asks the root to do something — it does not care whether the root is a single leaf or a structure of a hundred nested nodes.*
