# 🧪 Lab CA-09 — KISS & YAGNI: Simplify the Presenter

> 👤 **Individual Exercise** &nbsp;|&nbsp; 🗂️ Topic: Design Principles · KISS · YAGNI &nbsp;|&nbsp; 📐 Artifacts: `gateways/basket_presenter.py` (rewritten)

---

## 📖 Context

A well-meaning team member rewrote `BasketPresenter` to make it "more extensible and future-proof". They introduced a `FormatterStrategyRegistry`, an `AbstractTemplateFormatter`, and a `LocaleAwareDecimalRenderer` for locale support that was never requested.

The output is identical to the original. But the code is now 100 lines instead of 20, introduces four new classes and an abstract base class, and defers real locale support behind a placeholder that just calls `f"€{value:.2f}"` anyway.

Two principles apply here:

- **KISS (Keep It Simple, Stupid):** a solution should be as simple as the problem requires — no simpler, no more complex.
- **YAGNI (You Ain't Gonna Need It):** only implement functionality when it is actually needed, not when you imagine it might be needed in the future.

In this lab you replace `basket_presenter_v2.py` with a version that does exactly the same thing in a fraction of the code.

---

## ✅ Your Tasks

### 🔍 Step 1 — Identify Every YAGNI and KISS Violation

Open `basket_presenter_v2.py` (provided in this lab's directory) and annotate each violation before writing a single line of replacement code. Use the checklist below.

**YAGNI violations** — things that exist for requirements that were never confirmed:

- [ ] `LocaleAwareDecimalRenderer` — locale support is "planned for Q3" with no ticket, no API consumer, and no actual implementation. The `render` method calls `f"€{value:.2f}"` regardless of locale.
- [ ] `FormatterStrategyRegistry` — there are exactly two formatters and they are hardcoded. A registry adds lookup complexity for zero flexibility gain.
- [ ] `AbstractTemplateFormatter` — the template method pattern is only useful when the assembly order varies across subclasses. Here it is always header → body → footer with no variation.

**KISS violations** — things that are more complex than the problem requires:

- [ ] Three levels of indirection to call a format function: `BasketPresenter` → `registry.resolve()` → `formatter.format()` → `format_header/body/footer`
- [ ] A class hierarchy of depth 2 for logic that fits in two plain methods

> 💡 **Tip:** The test for YAGNI is not "could this be useful?" — almost anything could be useful. The test is "is there a confirmed, current requirement that makes this necessary?" If the answer is no, delete it.

---

### ✍️ Step 2 — Rewrite `BasketPresenter`

Replace `gateways/basket_presenter.py` with a simplified version. The rules:

- No abstract base classes
- No registry
- No locale renderer
- `format_basket` and `format_receipt` must produce **byte-for-byte identical output** to the original presenter
- The entire file must fit comfortably in under 30 lines

Start from this skeleton:

```python
from decimal import Decimal
from use_cases.dto import AddToBasketResponse, CheckoutResponse


class BasketPresenter:

    def format_basket(self, response: AddToBasketResponse) -> str:
        ...  # implement directly — no helpers needed

    def format_receipt(self, response: CheckoutResponse) -> str:
        ...  # implement directly — no helpers needed
```

---

### ✅ Step 3 — Verify Identical Output

Run `main.py` before and after your replacement. The terminal output must not change. If it does, check your string assembly line by line.

```bash
python main.py > before.txt   # run with the v2 presenter
# replace the file
python main.py > after.txt    # run with your simplified presenter
# compare
```

> 💡 **Tip:** When simplifying code, always verify behaviour first. "The output is the same" is the only valid test of equivalence here — line count and cleverness are irrelevant.

---

## 📦 Deliverable

1. 📄 `gateways/basket_presenter.py` — rewritten, under 30 lines, no abstract classes, no registry, no locale renderer
2. ✅ `python main.py` produces identical output to the version before this lab

---

> ✂️ *The best code is the code you did not write. Every class, every abstraction, every layer of indirection has a maintenance cost. Pay it only when the requirement actually arrives.*
