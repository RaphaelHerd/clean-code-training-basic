# 🧪 Lab CA-16 — Pylint: Enforcing Code Quality Across ShopFast

> 👤 **Individual Exercise** &nbsp;|&nbsp; 🗂️ Topic: Tools · Static Analysis · Code Quality &nbsp;|&nbsp; 📐 Artifacts: `.pylintrc` · fixed source files

---

## 📖 Context

ShopFast has grown across 15 labs. The architecture is clean and the patterns are in place — but individual files may have accumulated naming inconsistencies, missing type annotations, overly long lines, and unused variables that no design principle would catch.

**Pylint** is a static analysis tool that scans Python source code and reports violations across five categories: conventions (C), refactoring opportunities (R), warnings (W), errors (E), and fatal issues (F). It also produces a score out of 10, which gives you a single measurable indicator of code quality.

The goal of this lab is not a perfect 10 — it is a **score of 9.0 or above** with a `.pylintrc` that documents every deliberate rule exception and why it was made.

---

## ✅ Your Tasks

### 📦 Step 1 — Install Pylint

Install pylint into your project environment:

```bash
pip install pylint
```

Confirm the installation:

```bash
pylint --version
```

---

### 📊 Step 2 — Run Pylint and Record the Baseline Score

Run pylint against the entire ShopFast package:

```bash
pylint entities/ use_cases/ gateways/ infrastructure/ services/ main.py
```

Record the score from the final line of output:

```
Your code has been rated at X.XX/10
```

Write down every message category that appears. You will work through them systematically in the following steps.

> 💡 **Tip:** Do not fix anything yet. Read the full report first. Some violations cluster — fixing one naming convention issue may clear a dozen messages at once.

---

### 🔠 Step 3 — Fix Convention Violations (C)

Convention messages enforce naming rules, docstring presence, and line length. Work through each `C` message:

- **C0103 — invalid-name:** Variable or parameter names that are too short (e.g. `f`, `p`, `e`). Rename them to descriptive names.
- **C0114 / C0115 / C0116 — missing docstring:** Add a one-line docstring to every public module, class, and method that lacks one. Keep it short — one sentence is enough.
- **C0301 — line-too-long:** Break lines longer than 100 characters. Use Python's implicit string concatenation or backslash continuation.

---

### 🔧 Step 4 — Address Refactoring Suggestions (R)

Refactoring messages flag structural issues. Evaluate each one:

- **R0903 — too-few-public-methods:** Classes with fewer than two public methods. For Protocol classes and small data-only classes, this is expected. Disable per file with `# pylint: disable=too-few-public-methods` on the class line, and add a comment explaining why.
- **R0913 — too-many-arguments:** Constructors with more than five parameters. Consider whether a dataclass or configuration object could group related parameters.

> 💡 **Tip:** Not every refactoring suggestion requires action. Pylint is a guide, not a law. When you disable a rule, the inline comment is your contract with the next developer — make it informative.

---

### ⚠️ Step 5 — Fix Warnings (W)

Warning messages indicate likely bugs or bad practices:

- **W0611 — unused-import:** Remove imports that were added but never used.
- **W0612 — unused-variable:** Rename to `_` if the variable is intentionally unused (e.g. loop index).
- **W0622 — redefined-builtin:** A variable named `id`, `type`, or `list` shadows a Python built-in. Rename it — for example, `product_id` instead of `id`.

---

### 🚫 Step 6 — Create `.pylintrc`

Generate a default configuration file and edit it to document your team's agreed exceptions:

```bash
pylint --generate-rcfile > .pylintrc
```

In `.pylintrc`, update the following sections:

```ini
[MESSAGES CONTROL]
# Disable rules agreed by the ShopFast team:
# - too-few-public-methods: Protocol classes and simple value objects legitimately have one method
# - missing-module-docstring: top-level __init__.py files contain only layer docstrings
disable=too-few-public-methods,
        missing-module-docstring

[FORMAT]
max-line-length=100

[DESIGN]
max-args=6
```

---

### 🏁 Step 7 — Achieve a Score of 9.0 or Above

Re-run pylint:

```bash
pylint entities/ use_cases/ gateways/ infrastructure/ services/ main.py
```

If the score is below 9.0, continue fixing violations in order of impact. Errors (E) and Warnings (W) cost more per violation than Conventions (C). Focus on those first.

> 💡 **Tip:** `pylint --output-format=colorized` makes the report easier to scan in a terminal. Use `pylint path/to/file.py` to focus on one file at a time when tracking down a stubborn category.

---

## 📦 Deliverable

1. 📄 `.pylintrc` — checked into the project root, with documented exceptions and agreed format settings
2. ✅ `pylint entities/ use_cases/ gateways/ infrastructure/ services/ main.py` reports **9.0/10 or above**
3. ✅ Every disabled rule has an inline comment or a `.pylintrc` comment explaining why it was disabled

---

> 🔍 *A linter does not replace code review — but it catches the mechanical issues so reviewers can focus on the architectural ones. Run it before every commit, and violations never accumulate.*
