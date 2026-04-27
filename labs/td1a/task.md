# 🧪 Lab TD-01a — Automating Complexity Metrics with Flake8

> 💻 **Coding Lab** &nbsp;|&nbsp; 🗂️ Topic: Technical Debt · Static Analysis · Tooling &nbsp;|&nbsp; 📐 Artifacts: Flake8 complexity report

---

## 📖 Context

In Lab TD-01 you calculated Cyclomatic Complexity **by hand**. You counted decision points and filled in a table. That exercise built your understanding of what the metric means and why it matters.

In practice, however, no developer has the time to manually audit every function in a real codebase. That is where static analysis tooling comes in. **Flake8** with the **mccabe** plugin calculates Cyclomatic Complexity automatically — in seconds, for every function in the project. It works entirely offline with no remote connection required.

In this lab you will install Flake8, run it against the same `shopping_cart.py` from Lab TD-01, and compare its automated findings against the results you calculated manually.

---

## ✅ Your Tasks

### 📦 Step 1 — Install Flake8 and the mccabe Plugin

Install both packages into your Python environment:

```bash
pip install flake8 mccabe
```

Verify the installation:

```bash
python -m flake8 --version
```

> 💡 **Windows note:** On Windows, `flake8` is often not available as a standalone command because the Python scripts folder is not on the system PATH. Use `python -m flake8` throughout this lab instead — it works identically regardless of PATH configuration.

---

### ⚙️ Step 2 — Configure Flake8 for Complexity Reporting

Create a `.flake8` configuration file in the root of the `td1/` folder:

```ini
[flake8]
max-complexity = 5
```

Setting the threshold to `5` ensures Flake8 reports any function whose Cyclomatic Complexity exceeds that value. This is stricter than the threshold used in TD-01 and will surface more findings for discussion.

> 💡 **Tip:** In a production project, a threshold of `10` is the common industry standard. Start strict during the lab to see the tool in action.

---

### ▶️ Step 3 — Run Flake8 Against `shopping_cart.py`

From the `td1/` folder, run Flake8 with the mccabe complexity check enabled:

```bash
python -m flake8 --max-complexity=1 shopping_cart.py
```

Flake8 will print a report listing every function that exceeds the threshold, along with the exact complexity score:

```
shopping_cart.py:5:1: C901 'calculate_item_price' is too complex (3)
shopping_cart.py:18:1: C901 'calculate_shipping' is too complex (3)
shopping_cart.py:27:1: C901 'calculate_total_with_tax' is too complex (3)
```

Fill in the comparison table:

| | Manual Result (TD-01) | Flake8 Result |
|---|---|---|
| Functions reported | — | |
| Complexity score | 3 (all functions) | |
| Threshold used | >10 | 5 |
| Issue raised at threshold 10? | No | |

Now re-run with the standard threshold of `10` and observe the difference:

```bash
python -m flake8 --max-complexity=10 shopping_cart.py
```

- 🤔 Does Flake8 still report findings? What does that tell you about threshold choice?

---

### 💬 Step 4 — Reflect

Before finishing, discuss the following questions with your group:

- 🤔 Did Flake8 confirm the same complexity scores you calculated manually in TD-01?
- 🤔 Flake8 requires you to choose a threshold. What are the trade-offs of setting it too low vs. too high?
- 🤔 Where else in the development workflow should Flake8 run — locally before committing, in CI, or both?
- 🤔 Flake8 detects complexity but not duplication. What does that tell you about the limits of any single tool?

---

## 📦 Deliverable

A completed comparison table showing the automated Flake8 findings alongside your manual TD-01 complexity results, confirming that the tool correctly identifies the same scores you calculated by hand.

---

## 🔵 Optional Extension

Apply Flake8 to `order_processor.py` from Lab TD-02 with a threshold of `10`:

```bash
python -m flake8 --max-complexity=10 ../td2/order_processor.py
```

Compare the findings with the debt register from TD-02:

- Which issues does Flake8 detect?
- Which issues does Flake8 **not** detect — and why not?

This reveals the fundamental limit of complexity analysis: Flake8 can measure structural complexity, but it cannot detect duplication, security vulnerabilities, or architectural violations.

---

> 🚀 *Tooling amplifies understanding — but it cannot replace it. First learn to see the problem; then let the tool find it for you.*
