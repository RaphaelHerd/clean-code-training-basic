# 🧪 Lab CA-09 — KISS & YAGNI: Simplify the Presenter

> 👤 **Individual Exercise** &nbsp;|&nbsp; 🗂️ Topic: Design Principles · KISS · YAGNI &nbsp;|&nbsp; 📐 Artifacts: `gateways/basket_presenter.py` (rewritten)

---

## 📖 Context

A well-meaning team member rewrote `BasketPresenter` to make it "more extensible and future-proof". They introduced a `FormatterStrategyRegistry`, an `AbstractTemplateFormatter`, and a `LocaleAwareDecimalRenderer` for locale support that was never requested.

The output is identical to the original. But the code is now 110 lines instead of 20, introduces four new classes and an abstract base class, and defers real locale support behind a placeholder that just calls `f"€{value:.2f}"` anyway.

Two principles apply here:

- **KISS (Keep It Simple, Stupid):** a solution should be as simple as the problem requires — no simpler, no more complex.
- **YAGNI (You Ain't Gonna Need It):** only implement functionality when it is actually needed, not when you imagine it might be needed in the future.

Your job has two phases:

1. **Install** the over-engineered presenter and verify it produces output.
2. **Replace** it with a version that does exactly the same thing in under 30 lines.

Do not skip phase 1. Seeing the bloated code running makes every YAGNI and KISS violation concrete, and gives you the output to compare against.

---

## 🔌 Step 0 — Install First, Simplify Second

### 0a — Replace `gateways/basket_presenter.py`

Copy `basket_presenter_v2.py` from this lab directory over your existing `gateways/basket_presenter.py`:

```
gateways/
└── basket_presenter.py   ← replace with basket_presenter_v2.py
```

> Your existing simple presenter from CA-05 is replaced by this over-engineered version. That is intentional — you will restore simplicity in Step 2.

---

### 0b — Wire the presenter into `main.py`

Instantiate `BasketPresenter` in `main.py` and call both methods so you can see their output.

**Add the presenter to your wiring block:**

```python
from gateways.basket_presenter import BasketPresenter

presenter = BasketPresenter()
```

**After adding items to the basket, print the basket summary:**

```python
basket = basket_repo.find_by_id("B001")
print(presenter.format_basket(basket))
```

**After checkout, print the receipt:**

```python
print(presenter.format_receipt(basket))
```

> Both methods receive a `Basket` entity directly. `Basket.items` and `Basket.total_price` are all the presenter needs — no DTOs required here.

---

### 0c — Run and verify

```
python main.py
```

Expected output (your product names and prices will differ):

```
=== Your Basket ===
  Whole Milk 1L x3  €2.67
  Sourdough Bread x1  €2.49
  Butter 250g x2  €3.58
Total: €8.74

=== ALDI ShopFast Receipt ===
  Whole Milk 1L x3  €2.67
  Sourdough Bread x1  €2.49
  Butter 250g x2  €3.58
──────────────────────────
TOTAL:  €8.74
Thank you for shopping at ALDI!
```

The over-engineered presenter is running. **Save this output** — you will compare against it after your rewrite.

```bash
python main.py > before.txt
```

---

## 🔍 Step 1 — Identify Every YAGNI and KISS Violation

Open `gateways/basket_presenter.py` (your installed v2) and annotate each violation before writing a single line of replacement code.

**YAGNI violations** — things built for requirements that were never confirmed:

- [ ] `LocaleAwareDecimalRenderer` — locale support is "planned for Q3" with no ticket, no API consumer, and no working implementation. The `render` method calls `f"€{value:.2f}"` regardless of locale.
- [ ] `FormatterStrategyRegistry` — there are exactly two formatters and they are hardcoded. A registry adds lookup complexity for zero flexibility gain.
- [ ] `AbstractTemplateFormatter` — the template method pattern is only useful when assembly order varies across subclasses. Here it is always `header → body → footer` with no variation.

**KISS violations** — things more complex than the problem requires:

- [ ] Three levels of indirection to call a format function: `BasketPresenter` → `registry.resolve()` → `formatter.format()` → `format_header / format_body / format_footer`
- [ ] A class hierarchy of depth 2 for logic that fits in two plain methods

> 💡 **Tip:** The test for YAGNI is not "could this be useful?" — almost anything could be useful. The test is: "is there a confirmed, current requirement that makes this necessary?" If the answer is no, delete it.

---

## ✍️ Step 2 — Rewrite `BasketPresenter`

Replace `gateways/basket_presenter.py` with a simplified version. The rules:

- No abstract base classes
- No registry
- No locale renderer
- `format_basket` and `format_receipt` must produce **byte-for-byte identical output** to the v2
- The entire file must fit comfortably under 30 lines

Start from this skeleton:

```python
from entities.basket import Basket


class BasketPresenter:

    def format_basket(self, basket: Basket) -> str:
        ...  # implement directly — no helpers needed

    def format_receipt(self, basket: Basket) -> str:
        ...  # implement directly — no helpers needed
```

Both methods receive a `Basket` and access `basket.items` and `basket.total_price` directly. There is no intermediate class, no registry lookup, and no locale renderer.

---

## ✅ Step 3 — Verify Identical Output

Run `main.py` with your simplified presenter and diff the output against the file you saved in Step 0c:

```bash
python main.py > after.txt
diff before.txt after.txt
```

`diff` must produce no output. If it does, check your string assembly line by line against the v2's `format_header`, `format_body`, and `format_footer` methods.

> 💡 **Tip:** When simplifying code, always verify behaviour first. "The output is the same" is the only valid test of equivalence — line count and cleverness are irrelevant.

---

## 📦 Deliverable

1. 📄 `gateways/basket_presenter.py` — rewritten, under 30 lines, no abstract classes, no registry, no locale renderer
2. ✅ `diff before.txt after.txt` produces no output

---

> ✂️ *The best code is the code you did not write. Every class, every abstraction, every layer of indirection has a maintenance cost. Pay it only when the requirement actually arrives.*
