# 🧪 Lab CA-13-3 — Structural Patterns: Logging Proxy for the Repository

> 👤 **Individual Exercise** &nbsp;|&nbsp; 🗂️ Topic: Design Patterns · Proxy &nbsp;|&nbsp; 📐 Artifacts: `infrastructure/logging_basket_repository.py` · updated `main.py`

---

## 📖 Context

ShopFast currently has two `BasketRepository` implementations: `InMemoryBasketRepository` and `CsvBasketRepository`. Both work correctly — but neither records *who called what and when*. In a production system, auditing repository access is a cross-cutting concern: you need to know when a basket was saved, whether a lookup returned a result, and when a basket was deleted.

The naive fix is to add `print` or `logging` calls inside `InMemoryBasketRepository` and `CsvBasketRepository`. But that mixes two concerns in one class, and means the same logging code must be duplicated (or maintained) across every repository implementation.

The **Proxy** pattern solves this cleanly. A proxy is a surrogate object that implements the same interface as the real object. The client interacts with the proxy as if it were the real repository — the proxy intercepts every call, adds its own behaviour (logging, in this case), and forwards the call to the real repository it wraps. The real repository knows nothing about the proxy.

> *"Provide a surrogate or placeholder for another object to control access to it."*

---

## 🗂️ Participants (from the pattern)

| Participant | ShopFast role |
|---|---|
| **Subject** | `BasketRepository` ABC — the shared interface both proxy and real subject implement |
| **RealSubject** | `InMemoryBasketRepository` (or `CsvBasketRepository`) — does the actual work |
| **Proxy** | `LoggingBasketRepository` — intercepts calls, logs them, delegates to the real subject |
| **Client** | `AddToBasketUseCase`, `CheckoutUseCase` — interacts only with the `BasketRepository` interface, unaware of the proxy |

---

## ✅ Your Tasks

### 🔍 Step 1 — Identify Where Logging Belongs

Before writing any code, consider where logging could be added without the Proxy pattern, and why each option is worse:

| Option | Problem |
|---|---|
| Add logging inside `InMemoryBasketRepository` | Mixes I/O concern with storage concern; must be duplicated in `CsvBasketRepository` |
| Add logging inside the use cases | Use cases should not know about storage internals; violates SRP |
| Add logging inside `main.py` | Impossible — calls go through the use case, not directly through `main.py` |

The proxy is the correct place because it is the only object that sits between the caller and the real subject without belonging to either side.

---

### 🛡️ Step 2 — Implement `LoggingBasketRepository`

Create `infrastructure/logging_basket_repository.py`. The proxy accepts any `BasketRepository` as its wrapped real subject. It implements all three methods, logs a message for each, then delegates to the real subject.

```python
import datetime
from entities.basket import Basket
from use_cases.repositories import BasketRepository


class LoggingBasketRepository(BasketRepository):

    def __init__(self, wrapped: BasketRepository) -> None:
        self._wrapped = wrapped

    def save(self, basket: Basket) -> None:
        self._log(f"save  basket_id={basket.id!r}  items={len(basket.items)}")
        self._wrapped.save(basket)

    def find_by_id(self, basket_id: str) -> Basket | None:
        result = self._wrapped.find_by_id(basket_id)
        status = "HIT" if result is not None else "MISS"
        self._log(f"find  basket_id={basket_id!r}  [{status}]")
        return result

    def delete(self, basket_id: str) -> None:
        self._log(f"delete  basket_id={basket_id!r}")
        self._wrapped.delete(basket_id)

    def _log(self, message: str) -> None:
        timestamp = datetime.datetime.now().strftime("%H:%M:%S.%f")[:-3]
        print(f"[BasketRepository] {timestamp}  {message}")
```

Key points to notice:
- `LoggingBasketRepository` extends `BasketRepository` — the client sees a `BasketRepository`, not a proxy.
- The constructor accepts *any* `BasketRepository` — it can wrap `InMemoryBasketRepository`, `CsvBasketRepository`, or even `SingletonBasketRepository` from the previous lab.
- `find_by_id` logs the result *after* the real call — the proxy must let the real subject act first, then record what happened.
- `_log` is a private helper; it is not part of the `BasketRepository` interface and is invisible to the client.

> 💡 **Tip:** Notice that `find_by_id` calls `self._wrapped.find_by_id(basket_id)` and stores the result *before* logging. This ensures the log reflects the actual outcome, not a prediction.

---

### ✅ Step 3 — Verify Transparent Behaviour

Open a Python REPL and confirm the proxy is invisible to the caller:

```python
from infrastructure.in_memory_basket_repository import InMemoryBasketRepository
from infrastructure.logging_basket_repository import LoggingBasketRepository
from entities.basket import Basket
from use_cases.repositories import BasketRepository

real_repo = InMemoryBasketRepository()
proxy = LoggingBasketRepository(real_repo)

# The proxy satisfies the same interface
assert isinstance(proxy, BasketRepository)

proxy.save(Basket(id="basket-1"))
# Prints: [BasketRepository] 10:42:01.123  save  basket_id='basket-1'  items=0

result = proxy.find_by_id("basket-1")
# Prints: [BasketRepository] 10:42:01.124  find  basket_id='basket-1'  [HIT]

result = proxy.find_by_id("basket-99")
# Prints: [BasketRepository] 10:42:01.125  find  basket_id='basket-99'  [MISS]
```

The use cases only ever type-check against `BasketRepository`. The proxy passes that check — the client code requires zero changes.

---

### 🔌 Step 4 — Wrap the Repository in `main.py`

Open `main.py`. Wrap the existing repository in the logging proxy before injecting it into the use cases. Only two lines change — the import and the wrapping line.

```python
from infrastructure.logging_basket_repository import LoggingBasketRepository

# Wrap the existing repository — nothing else changes
basket_repo = LoggingBasketRepository(InMemoryBasketRepository())
```

Run `main.py`. The receipt output must be identical to previous labs. In addition, every repository call now produces a timestamped log line:

```
[BasketRepository] 10:42:01.210  save  basket_id='basket-1'  items=1
[BasketRepository] 10:42:01.211  find  basket_id='basket-1'  [HIT]
[BasketRepository] 10:42:01.212  save  basket_id='basket-1'  items=2
...
```

> 💡 **Tip:** The proxy can also be stacked. Wrapping a `CsvBasketRepository` inside `LoggingBasketRepository` inside `SingletonBasketRepository` is valid — each layer adds one concern without knowing about the others.

---

### 🔎 Step 5 — Compare: Proxy vs. Inheritance

A common alternative to the Proxy is to subclass the real implementation and override its methods to add logging. Work through this comparison table:

| | Proxy (composition) | Subclass (inheritance) |
|---|---|---|
| Works with any implementation | ✅ wrap `InMemoryBasketRepository` or `CsvBasketRepository` | ❌ must subclass each one separately |
| Real subject can be swapped at runtime | ✅ pass a different `wrapped` | ❌ fixed at compile time |
| Real subject must be a concrete class | ❌ proxy needs an interface | ✅ subclass can access protected members |
| Follows Dependency Inversion | ✅ depends on the `BasketRepository` ABC | ❌ depends on a concrete class |

The composition-based Proxy is more flexible. Inheritance-based logging would require a `LoggingInMemoryBasketRepository` *and* a `LoggingCsvBasketRepository` — two classes doing the same thing.

---

### 💬 Step 6 — Reflect

Discuss the following questions with your group:

- 🤔 The Proxy adds logging. What other cross-cutting concerns could be added using the same pattern without touching the real repository? (Think: caching, access control, retry on failure.)
- 🤔 `_log` currently calls `print()`. How would you change `LoggingBasketRepository` to write to a file or a logging framework instead — and would that change require touching any use case or gateway?
- 🤔 The PPT describes four proxy variants: remote, virtual, protection, and smart reference. Which variant is `LoggingBasketRepository`? Could the same class be classified as more than one?

---

## 📦 Deliverable

1. 📄 `infrastructure/logging_basket_repository.py` — `LoggingBasketRepository` implementing `BasketRepository`, wrapping any real subject and logging every call
2. 📄 `main.py` — existing repository wrapped in `LoggingBasketRepository` (two lines changed)
3. ✅ `python main.py` produces the same receipt output as before, plus a timestamped log line for every repository operation

---

## 🔵 Optional Extension

Apply the same proxy pattern to `ProductRepository` as a **caching proxy**: the first call to `find_by_id` fetches from the real repository and stores the result; subsequent calls for the same `product_id` return the cached value without hitting the real subject.

```python
class CachingProductRepository(ProductRepository):

    def __init__(self, wrapped: ProductRepository) -> None:
        self._wrapped = wrapped
        self._cache: dict[str, Product | None] = {}

    def find_by_id(self, product_id: str) -> Product | None:
        if product_id not in self._cache:
            self._cache[product_id] = self._wrapped.find_by_id(product_id)
        return self._cache[product_id]

    def list_all(self) -> list[Product]:
        return self._wrapped.list_all()
```

Wrap `InMemoryProductRepository` in `CachingProductRepository` in `main.py` and confirm the receipt output is unchanged. This demonstrates that the same structural pattern solves a different problem — without changing a single use case.

---

> 🪞 *The Proxy stands in for the real object. The client sees the interface; the proxy decides what happens before and after each call. Infrastructure concerns — logging, caching, access control — belong in the proxy, not in the business logic.*
