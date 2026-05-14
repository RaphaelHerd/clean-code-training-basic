# 🧪 Lab CA-13-1 — Creational Patterns: Singleton Repository

> 👤 **Individual Exercise** &nbsp;|&nbsp; 🗂️ Topic: Design Patterns · Singleton &nbsp;|&nbsp; 📐 Artifacts: `infrastructure/singleton_basket_repository.py` · updated `main.py`

---

## 📖 Context

ShopFast's `InMemoryBasketRepository` stores baskets in a plain Python dictionary. This works perfectly as long as the entire application creates **exactly one** instance of it and passes it everywhere via dependency injection — which `main.py` currently does.

But what happens when a second component instantiates its own repository? Each instance gets its own empty dictionary. A basket added through one instance is invisible to the other. In a system with multiple controllers, background jobs, or integration test helpers, this silent data loss is a real risk.

The **Singleton** pattern guarantees that a class has only one instance, no matter how many times it is instantiated. All callers share the same object — and therefore the same underlying data store.

> *"Ensure a class has only one instance and provide a global point of access to it."*

In this lab you first reproduce the problem with two separate `InMemoryBasketRepository` instances, then apply the Singleton pattern to eliminate it.

---

## ✅ Your Tasks

### 🔍 Step 1 — Reproduce the Problem

Before writing any Singleton code, open a Python REPL from your project root and run the following snippet to observe the problem the pattern solves:

```python
from infrastructure.in_memory_basket_repository import InMemoryBasketRepository
from entities.basket import Basket

repo_a = InMemoryBasketRepository()
repo_b = InMemoryBasketRepository()

repo_a.save(Basket(id="basket-1"))

print(repo_a.find_by_id("basket-1"))  # Expected: Basket(id='basket-1', ...)
print(repo_b.find_by_id("basket-1"))  # Expected: None  ← the problem
```

`repo_a` and `repo_b` are different objects with different dictionaries. A basket saved in one does not exist in the other.

> 💡 **Tip:** In ShopFast's current `main.py` this problem does not appear because dependency injection ensures only one instance is created and passed everywhere. The Singleton pattern provides a second line of defence — it makes the guarantee structural rather than relying on discipline at the call site.

---

### 🏗️ Step 2 — Implement `SingletonBasketRepository`

Create `infrastructure/singleton_basket_repository.py`. Apply the Singleton pattern using Python's `__new__` method. The class stores its single instance in a class-level variable and returns the same object on every instantiation call.

```python
from entities.basket import Basket
from use_cases.repositories import BasketRepository


class SingletonBasketRepository(BasketRepository):
    _instance: "SingletonBasketRepository | None" = None
    _baskets: dict[str, Basket]

    def __new__(cls) -> "SingletonBasketRepository":
        instance = cls._instance
        if instance is None:
            instance = super().__new__(cls)
            instance._baskets = {}
            cls._instance = instance
        return instance

    def save(self, basket: Basket) -> None:
        self._baskets[basket.id] = basket

    def find_by_id(self, basket_id: str) -> Basket | None:
        return self._baskets.get(basket_id)

    def delete(self, basket_id: str) -> None:
        self._baskets.pop(basket_id, None)
```

The key detail is in `__new__`: if `_instance` is already set, Python returns the existing object instead of creating a new one. The `__init__` method is intentionally omitted — initialising `_baskets` inside `__init__` would reset the dictionary on every call, defeating the purpose.

> 💡 **Tip:** `_instance` is a **class variable**, not an instance variable. It belongs to `SingletonBasketRepository` itself, not to any particular object. This is what makes the guarantee hold across all callers.

---

### ✅ Step 3 — Verify the Singleton Guarantee

Confirm the fix in the REPL using the same snippet from Step 1, now with `SingletonBasketRepository`:

```python
from infrastructure.singleton_basket_repository import SingletonBasketRepository
from entities.basket import Basket

repo_a = SingletonBasketRepository()
repo_b = SingletonBasketRepository()

print(repo_a is repo_b)  # Expected: True  ← same object

repo_a.save(Basket(id="basket-1"))

print(repo_a.find_by_id("basket-1"))  # Expected: Basket(id='basket-1', ...)
print(repo_b.find_by_id("basket-1"))  # Expected: Basket(id='basket-1', ...)  ← fixed
```

Both variables refer to the same object. A basket saved through `repo_a` is immediately visible through `repo_b`.

---

### 🔌 Step 4 — Swap in `main.py`

Open `main.py`. Replace the `InMemoryBasketRepository` instantiation with `SingletonBasketRepository`. This is the only line that changes — the rest of the wiring is untouched because `SingletonBasketRepository` implements the same `BasketRepository` interface.

```python
# Before:
from infrastructure.in_memory_basket_repository import InMemoryBasketRepository
basket_repo = InMemoryBasketRepository()

# After:
from infrastructure.singleton_basket_repository import SingletonBasketRepository
basket_repo = SingletonBasketRepository()
```

Run `main.py` and confirm the output is identical to previous labs.

---

### 🔎 Step 5 — Understand the Trade-offs

The Singleton pattern is one of the most debated in software design. Before finishing, work through this checklist of trade-offs:

| Consideration | Detail |
|---|---|
| **Shared state** | All callers share the same data. This is the goal — but it also means tests that modify the repository affect each other unless the instance is reset between runs. |
| **Testability** | Add a `reset()` class method to clear `_instance` between unit tests. Without it, test order matters. |
| **Thread safety** | The `__new__` implementation above is not thread-safe. In a concurrent system, two threads could both pass the `if cls._instance is None` check simultaneously. A lock would be needed. |
| **vs. Dependency Injection** | `main.py` already prevents duplicate instances via DI. The Singleton adds a structural guarantee on top — neither approach replaces the other. |

Add a `reset` class method to `SingletonBasketRepository` to support test isolation:

```python
@classmethod
def reset(cls) -> None:
    cls._instance = None
```

> 💡 **Tip:** Expose `reset()` only for tests. In production code, resetting a Singleton is almost always a sign that the Singleton should not have been used. Here it is justified because the in-memory store is explicitly a test/demo infrastructure.

---

### 💬 Step 6 — Reflect

Discuss the following questions with your group:

- 🤔 ShopFast already uses dependency injection in `main.py` to ensure a single repository instance. What does the Singleton add on top of that? Is the additional protection worth the trade-offs?
- 🤔 Would it make sense to apply the Singleton pattern to `InMemoryProductRepository` as well? Why or why not?
- 🤔 If ShopFast moved from in-memory storage to a real database, would the Singleton pattern still be appropriate for the repository — or would a connection pool be a better fit?

---

## 📦 Deliverable

1. 📄 `infrastructure/singleton_basket_repository.py` — `SingletonBasketRepository` implementing `BasketRepository`, with Singleton guarantee via `__new__` and a `reset()` class method
2. 📄 `main.py` — `InMemoryBasketRepository` replaced with `SingletonBasketRepository` (one import and one instantiation line changed)
3. ✅ REPL verification confirms `repo_a is repo_b` returns `True` and that a basket saved through one reference is visible through the other

---

> 🔒 *The Singleton pattern makes a structural promise: no matter how many times you ask for an instance, you always get the same one. Use it when shared state is required by design — and document why, so the next developer does not accidentally break the guarantee.*
