# 🧪 Lab CA-17 — Architecture Testing with PyTestArch

> 👤 **Individual Exercise** &nbsp;|&nbsp; 🗂️ Topic: Tools · Architecture Testing · Static Analysis &nbsp;|&nbsp; 📐 Artifacts: `tests/test_architecture.py`

---

## 📖 Context

Throughout this workshop you have carefully maintained the dependency rule: entities know nothing about outer layers, use cases depend only on interfaces and entities, and infrastructure is always on the outside. But what happens in three months when a new developer joins the team and accidentally imports `CsvBasketRepository` directly into a use case? The architecture silently breaks — and no one notices until the damage is done.

**PyTestArch** is the Python port of ArchUnit. It allows you to write the dependency rules of your architecture as automated tests. These tests run alongside your regular test suite — in CI, on every commit — and will immediately flag any violation of the rules you have defined. The architecture enforces itself.

In this lab you will install PyTestArch and write a suite of architecture tests for ShopFast.

---

## ✅ Your Tasks

### 📦 Step 1 — Install PyTestArch

Install PyTestArch and pytest into your Python environment:

```bash
pip install pytestarch pytest
```

Verify the installation:

```bash
python -m pytest --version
```

---

### 📁 Step 2 — Prepare the Project Structure

Create a `tests/` folder at the root of the project and add a new file `test_architecture.py`.

Also add an `__init__.py` to the project root so that PyTestArch can import it as the `shopfast` package:

```
shopfast/                   ← your project root folder, named "shopfast"
├── __init__.py             ← NEW: makes the root a Python package
├── entities/
├── use_cases/
├── gateways/
├── infrastructure/
├── services/
├── tests/
│   └── test_architecture.py
└── main.py
```

> 💡 **Tip:** If your project folder is not named `shopfast`, either rename it or update the `MODULE_PATH` constant in Step 3 to match your folder name.

---

### 🏗️ Step 3 — Set Up the Architecture Fixture

Open `tests/test_architecture.py` and define a pytest fixture that loads the project structure for PyTestArch to analyse:

```python
# tests/test_architecture.py

import pytest
from pytestarch import get_evaluable_architecture, Rule


PROJECT_ROOT = ".."       # parent directory of the shopfast package
MODULE_PATH = "shopfast"  # the project root folder, now a Python package


@pytest.fixture(scope="module")
def architecture():
    return get_evaluable_architecture(PROJECT_ROOT, MODULE_PATH)
```

The fixture loads the entire `shopfast` package and makes it available to all tests in the file.

---

### ✅ Step 4 — Write the Architecture Rules

Add the following test functions, each verifying one of the dependency rules you have applied throughout the workshop:

**Rule 1 — Entities must not import from infrastructure:**

```python
def test_entities_do_not_depend_on_infrastructure(architecture):
    rule = (
        Rule()
        .modules_that()
        .are_sub_modules_of("shopfast.entities")
        .should_not()
        .import_modules_that()
        .are_sub_modules_of("shopfast.infrastructure")
    )
    rule.assert_applies(architecture)
```

**Rule 2 — Entities must not import from use cases:**

```python
def test_entities_do_not_depend_on_use_cases(architecture):
    rule = (
        Rule()
        .modules_that()
        .are_sub_modules_of("shopfast.entities")
        .should_not()
        .import_modules_that()
        .are_sub_modules_of("shopfast.use_cases")
    )
    rule.assert_applies(architecture)
```

**Rule 3 — Use cases must not import from infrastructure:**

```python
def test_use_cases_do_not_depend_on_infrastructure(architecture):
    rule = (
        Rule()
        .modules_that()
        .are_sub_modules_of("shopfast.use_cases")
        .should_not()
        .import_modules_that()
        .are_sub_modules_of("shopfast.infrastructure")
    )
    rule.assert_applies(architecture)
```

**Rule 4 — Gateways must not import from infrastructure:**

```python
def test_gateways_do_not_depend_on_infrastructure(architecture):
    rule = (
        Rule()
        .modules_that()
        .are_sub_modules_of("shopfast.gateways")
        .should_not()
        .import_modules_that()
        .are_sub_modules_of("shopfast.infrastructure")
    )
    rule.assert_applies(architecture)
```

---

### ▶️ Step 5 — Run the Architecture Tests

Run the full test suite from the **parent directory** of your project (one level above `shopfast/`):

```bash
python -m pytest shopfast/tests/test_architecture.py -v
```

All four tests should pass. The output should look similar to:

```
shopfast/tests/test_architecture.py::test_entities_do_not_depend_on_infrastructure PASSED
shopfast/tests/test_architecture.py::test_entities_do_not_depend_on_use_cases      PASSED
shopfast/tests/test_architecture.py::test_use_cases_do_not_depend_on_infrastructure PASSED
shopfast/tests/test_architecture.py::test_gateways_do_not_depend_on_infrastructure  PASSED

4 passed in 0.42s
```

---

### 🔥 Step 6 — Deliberately Break a Rule

To see PyTestArch catch a violation, temporarily add the following import to `entities/basket.py`:

```python
from infrastructure.csv_basket_repository import CsvBasketRepository
```

Re-run the tests:

```bash
python -m pytest shopfast/tests/test_architecture.py -v
```

PyTestArch will immediately report a failure:

```
FAILED shopfast/tests/test_architecture.py::test_entities_do_not_depend_on_infrastructure
```

Remove the import and confirm all tests pass again before continuing.

---

### 💬 Step 7 — Reflect

Before finishing, discuss the following questions with your group:

- 🤔 Without PyTestArch, how would you have detected the violation you introduced in Step 6?
- 🤔 At which point in the development workflow should these architecture tests run — locally, in CI, or both?
- 🤔 Who is responsible for defining and maintaining architecture rules in a real team?

---

## 📦 Deliverable

A `tests/test_architecture.py` file containing four passing architecture rules that enforce the Clean Architecture dependency constraints of ShopFast. All rules are automatically verified on every test run.

---

## 🔵 Optional Extension

Add two additional rules to further strengthen the architecture tests:

**Rule 5 — Infrastructure must only be imported by `main`:**

```python
def test_infrastructure_is_only_imported_by_main(architecture):
    rule = (
        Rule()
        .modules_that()
        .are_sub_modules_of("shopfast.infrastructure")
        .should_only_be_imported_by_modules_that()
        .are_named("shopfast.main")
    )
    rule.assert_applies(architecture)
```

**Rule 6 — Use cases must import from entities (business logic rests on the domain):**

```python
def test_use_cases_depend_on_entities(architecture):
    rule = (
        Rule()
        .modules_that()
        .are_sub_modules_of("shopfast.use_cases")
        .should()
        .import_modules_that()
        .are_sub_modules_of("shopfast.entities")
    )
    rule.assert_applies(architecture)
```

---

> 🚀 *Architecture rules written as tests never go stale — they break the build before they can be forgotten.*
