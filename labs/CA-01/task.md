# 🧪 Lab CA-01 — Screaming Architecture: The ShopFast Project Skeleton

> 👤 **Individual Exercise** &nbsp;|&nbsp; 🗂️ Topic: Clean Architecture · Screaming Architecture &nbsp;|&nbsp; 📐 Artifacts: Project folder structure · Layer docstrings · `main.py`

---

## 📖 Context

Before writing a single line of business logic, a well-designed system communicates its purpose through its structure. Robert C. Martin calls this **Screaming Architecture**: anyone who opens the project should immediately understand what the system *does* — not what framework it uses.

ShopFast will be built using four concentric layers from Clean Architecture. Each layer has a strict rule about what it may import. Getting the structure right now means every subsequent lab places its code in exactly the right place without debate.

In this lab you create the empty skeleton that all 16 remaining labs will build on top of. There is no business logic here — only folders, docstrings, and a single entry point.

---

## ✅ Your Tasks

### 📁 Step 1 — Create the Four Layer Packages

Create the following folder structure inside your working directory. Each folder must contain an `__init__.py` file.

```
shopfast/
├── entities/
│   └── __init__.py
├── use_cases/
│   └── __init__.py
├── gateways/
│   └── __init__.py
├── infrastructure/
│   └── __init__.py
└── main.py
```

> 💡 **Tip:** In Python, a folder becomes a package the moment it contains an `__init__.py`. Without it, imports between layers will fail in later labs.

---

### 📝 Step 2 — Document Each Layer's Purpose

Open each `__init__.py` and add a module-level docstring that states precisely what belongs in that layer and what is forbidden. Use the rules below as your guide.

| Package | Contains | Must never import from |
|---|---|---|
| `entities/` | Pure Python domain objects — `Product`, `BasketItem`, `Basket`, `Promotion`. No framework code, no I/O. | `use_cases`, `gateways`, `infrastructure` |
| `use_cases/` | Application business rules — use case classes, repository ABCs, DTOs, protocols, events. | `gateways`, `infrastructure` |
| `gateways/` | Controllers, presenters, builders — translate between the outside world and use case DTOs. | `infrastructure` |
| `infrastructure/` | Concrete implementations — CSV repositories, in-memory stores, observers. May use the standard library and third-party packages freely. | *(no restriction — outermost layer)* |

**Example** for `entities/__init__.py`:

```python
"""
entities — the innermost layer.

Contains pure Python domain objects: Product, BasketItem, Basket, Promotion.
No imports from use_cases, gateways, or infrastructure are permitted here.
These classes must be runnable without a web server, database, or test framework.
"""
```

Write equivalent docstrings for the remaining three packages in your own words.

> 💡 **Tip:** These docstrings are not decoration — they are the architectural contract your team agrees to uphold. Future code reviews start here.

---

### 🚀 Step 3 — Create the Entry Point

Create `main.py` at the root of the `shopfast/` directory with the following content:

```python
"""
main — the assembly layer.

The only file in the project that may import from all four layers.
Responsible for instantiating concrete implementations and wiring
them together via dependency injection.
"""


def main() -> None:
    print("ShopFast is starting up...")


if __name__ == "__main__":
    main()
```

Run it to confirm your Python environment is working:

```bash
python main.py
```

Expected output:

```
ShopFast is starting up...
```

---

### 🔍 Step 4 — Verify the Structure Screams "Checkout System"

Step back from your editor and look at the folder tree. Ask yourself:

- Can you tell this is a **grocery checkout system** from the folder names alone?
- Is there any folder name that suggests a **framework** (e.g. `controllers/`, `models/`, `views/`) rather than a **business concept**?
- Do the layer names communicate **what the code does**, not **how it is implemented**?

If you answered *no* to the first question or *yes* to the second, reconsider your naming before moving on. The folder names will guide every teammate who opens this project for the first time.

> 💡 **Tip:** Compare the `shopfast/` folder to a typical Django or Flask project layout. Notice that Django calls its layers `models/`, `views/`, and `urls/` — names that scream "Django", not "checkout". Screaming Architecture insists the business domain takes priority.

---

## 📦 Deliverable

A working Python project with the following properties:

1. 📁 Four packages (`entities/`, `use_cases/`, `gateways/`, `infrastructure/`), each with an `__init__.py` containing a meaningful layer docstring
2. 🚀 A `main.py` entry point that runs without errors
3. 🔍 A folder structure that communicates "grocery checkout system" to a first-time reader without them opening a single source file

---

> 🏗️ *The skeleton you created here is the foundation every future lab builds on. A clean structure now prevents misplaced files, wrong-direction imports, and architecture debates later — keep it.*
