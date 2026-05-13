# 🧪 Lab CA-09 — KISS & YAGNI: Simplify the Presenter

> 👤 **Individual Exercise** &nbsp;|&nbsp; 🗂️ Topic: Design Principles · KISS · YAGNI &nbsp;|&nbsp; 📐 Artifacts: `gateways/basket_presenter.py` (rewritten)

---

## 📖 Context

A well-meaning team member rewrote `BasketPresenter` to make it "more extensible and future-proof". They introduced a `FormatterStrategyRegistry`, an `AbstractTemplateFormatter`, and a `LocaleAwareDecimalRenderer` for locale support that was never requested.

The output is identical to the original. But the code is now far longer, introduces multiple extra classes, and hides two simple formatting operations behind several layers of indirection.

Two principles apply here:

- **KISS (Keep It Simple, Stupid):** a solution should be as simple as the problem requires — no simpler, no more complex.
- **YAGNI (You Ain't Gonna Need It):** only implement functionality when it is actually needed, not when you imagine it might be needed in the future.

Your job has two phases:

1. **Install** the over-engineered presenter and verify it produces output.
2. **Replace** it with a version that does exactly the same thing directly.

Do not skip phase 1. Seeing the bloated code running makes every YAGNI and KISS violation concrete, and gives you output to compare against.

---

## 🔌 Step 0 — Install First, Simplify Second

### 0a — Replace `gateways/basket_presenter.py`

Copy `basket_presenter_v2.py` from this lab directory over your existing presenter:

```text
gateways/
└── basket_presenter.py   ← replace with basket_presenter_v2.py
```

> 💡 **Tip:** Your existing simple presenter from CA-05 is replaced by this over-engineered version. That is intentional — you will restore simplicity in Step 2.

---

### 0b — Run and save the baseline output

Run the application and save the output:

```bash
python main.py > before.txt
```

The presenter still receives response DTOs from the use cases:

- `AddToBasketResponse` for basket summaries
- `CheckoutResponse` for receipts

The output should still include basket summaries after adding items and a receipt after checkout.

---

## ✅ Your Tasks

### 🔍 Step 1 — Identify Every YAGNI and KISS Violation

Open the installed `gateways/basket_presenter.py` and annotate each violation before writing replacement code.

**YAGNI violations** — things built for requirements that were never confirmed:

- [ ] `LocaleAwareDecimalRenderer` — locale support is "planned", but only one fake locale exists and the renderer still returns the same euro format.
- [ ] `FormatterStrategyRegistry` — there are exactly two formatters and both are hard-coded in the constructor.
- [ ] `AbstractTemplateFormatter` — the template method pattern is useful when assembly order varies across subclasses. Here it is always header → body → footer.

**KISS violations** — things more complex than the problem requires:

- [ ] Three levels of indirection to call a format function: `BasketPresenter` → `registry.resolve()` → `formatter.format()` → `format_header / format_body / format_footer`
- [ ] A class hierarchy for logic that fits in two direct methods
- [ ] A fake locale abstraction that makes the code look internationalised without actually providing locale behavior

> 💡 **Tip:** The test for YAGNI is not "could this be useful?" Almost anything could be useful. The test is: "is there a confirmed, current requirement that makes this necessary?"

---

### ✍️ Step 2 — Rewrite `BasketPresenter`

Replace `gateways/basket_presenter.py` with a simplified DTO-based implementation. The rules:

- No abstract base classes
- No registry
- No locale renderer
- `format_basket` and `format_receipt` must produce identical output to `basket_presenter_v2.py`
- The entire file should fit comfortably under 30 lines

Start from this skeleton:

```python
from use_cases.dto import AddToBasketResponse, CheckoutResponse


class BasketPresenter:

    def format_basket(self, response: AddToBasketResponse) -> str:
        ...

    def format_receipt(self, response: CheckoutResponse) -> str:
        ...
```

A direct implementation is enough:

```python
class BasketPresenter:

    def format_basket(self, response: AddToBasketResponse) -> str:
        lines = ["=== Current Basket ==="]
        lines.extend(response.receipt_lines)
        lines.append("-" * 22)
        lines.append(f"Total:  €{response.total_price:.2f}  ({response.item_count} items)")
        return "\n".join(lines)

    def format_receipt(self, response: CheckoutResponse) -> str:
        lines = ["=== ALDI ShopFast Receipt ==="]
        lines.extend(response.receipt_lines)
        lines.append("-" * 26)
        lines.append(f"TOTAL:  €{response.total_price:.2f}")
        lines.append("Thank you for shopping at ALDI!")
        return "\n".join(lines)
```

Both methods receive a DTO and assemble the string directly. There is no intermediate formatter, registry lookup, or fake locale object.

---

### ✅ Step 3 — Verify Identical Output

Run `main.py` with your simplified presenter:

```bash
python main.py > after.txt
```

Then compare against the saved baseline:

```bash
diff before.txt after.txt
```

On Windows PowerShell, use:

```powershell
Compare-Object (Get-Content before.txt) (Get-Content after.txt)
```

The diff must produce no output. If it does, check your string assembly line by line against the v2 formatter methods.

> 💡 **Tip:** When simplifying code, always verify behaviour first. "The output is the same" is the only valid test of equivalence — line count and cleverness are irrelevant.

---

## 📦 Deliverable

1. 📄 `gateways/basket_presenter.py` — rewritten, under 30 lines, no abstract classes, no registry, no locale renderer
2. ✅ `diff before.txt after.txt` produces no output

---

> ✂️ *The best code is the code you did not write. Every class, every abstraction, every layer of indirection has a maintenance cost. Pay it only when the requirement actually arrives.*
