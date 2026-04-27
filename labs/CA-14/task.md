# 🧪 Lab CA-14 — Observer: Checkout Event System

> 👤 **Individual Exercise** &nbsp;|&nbsp; 🗂️ Topic: Design Patterns · Observer &nbsp;|&nbsp; 📐 Artifacts: `use_cases/events.py` · `infrastructure/loyalty_points_observer.py` · `infrastructure/stock_management_observer.py` · `infrastructure/email_receipt_observer.py` · updated use case and `main.py`

---

## 📖 Context

When a checkout completes, ShopFast must trigger three downstream actions: award loyalty points, decrement stock, and send an email receipt. The naive solution is to call each service directly from `CheckoutUseCase`. This creates three new dependencies in the use case, each of which will grow over time.

The **Observer** pattern solves this: `CheckoutUseCase` publishes a `CheckoutCompletedEvent` to an `EventBus` and immediately returns. The event bus notifies every registered observer independently. The use case has no knowledge of who is listening.

Adding a fourth action — for example, triggering a push notification — requires writing one new class and registering it in `main.py`. The use case is untouched.

This lab modifies `CheckoutUseCase` again to accept a `PromotionFactory`. The constructor gains one more parameter (`EventBus`) and `execute` publishes an event after building the response. Open `use_cases/checkout_use_case.py` from that state before starting Step 5.

---

## ✅ Your Tasks

### 📣 Step 1 — Define `CheckoutCompletedEvent` and `EventBus`

Create `use_cases/events.py`. The event is a simple dataclass. The `EventBus` holds a list of callbacks and invokes them all when an event is published.

```python
from dataclasses import dataclass
from decimal import Decimal
from typing import Callable


@dataclass
class CheckoutCompletedEvent:
    basket_id: str
    total_price: Decimal
    item_count: int
    receipt_lines: list[str]


class EventBus:

    def __init__(self) -> None:
        self._handlers: list[Callable[[CheckoutCompletedEvent], None]] = []

    def subscribe(self, handler: Callable[[CheckoutCompletedEvent], None]) -> None:
        self._handlers.append(handler)

    def publish(self, event: CheckoutCompletedEvent) -> None:
        for handler in self._handlers:
            handler(event)
```

> 💡 **Tip:** Using a `Callable` type hint rather than an abstract `Observer` class keeps the API lightweight. Any function — method, lambda, or standalone function — can subscribe to the bus without needing to inherit from a base class.

---

### 🏆 Step 2 — Write `LoyaltyPointsObserver`

Create `infrastructure/loyalty_points_observer.py`. This observer awards one loyalty point per euro spent and prints a confirmation.

```python
from use_cases.events import CheckoutCompletedEvent


class LoyaltyPointsObserver:

    def __call__(self, event: CheckoutCompletedEvent) -> None:
        points = int(event.total_price)
        print(f"[Loyalty] Awarded {points} points for basket '{event.basket_id}'.")
```

Implement `__call__` so the observer can be passed directly to `EventBus.subscribe` as a callable.

---

### 📦 Step 3 — Write `StockManagementObserver`

Create `infrastructure/stock_management_observer.py`. This observer logs a stock decrement message for each item in the receipt. In a real system it would call a stock management API.

```python
from use_cases.events import CheckoutCompletedEvent


class StockManagementObserver:

    def __call__(self, event: CheckoutCompletedEvent) -> None:
        print(f"[Stock] Processing {event.item_count} line(s) for basket '{event.basket_id}'.")
        for line in event.receipt_lines:
            print(f"  [Stock] Decrement: {line}")
```

---

### 📧 Step 4 — Write `EmailReceiptObserver`

Create `infrastructure/email_receipt_observer.py`. This observer simulates sending a receipt email.

```python
from use_cases.events import CheckoutCompletedEvent


class EmailReceiptObserver:

    def __call__(self, event: CheckoutCompletedEvent) -> None:
        print(f"[Email] Sending receipt for basket '{event.basket_id}' (total: €{event.total_price:.2f}).")
```

---

### ✏️ Step 5 — Update `CheckoutUseCase`

Open `use_cases/checkout_use_case.py`. Add an `EventBus` constructor parameter. At the end of `execute`, after building the response, publish a `CheckoutCompletedEvent`.

```python
from use_cases.events import EventBus, CheckoutCompletedEvent

class CheckoutUseCase:

    def __init__(self, basket_repository, pricing_service, promotion_factory, event_bus: EventBus) -> None:
        ...
        self._event_bus = event_bus

    def execute(self, request: CheckoutRequest) -> CheckoutResponse:
        ...
        # build response first
        response = CheckoutResponse(...)

        # publish after building the response — observers may print, but the use case has already returned its value
        self._event_bus.publish(CheckoutCompletedEvent(
            basket_id=response.basket_id,
            total_price=response.total_price,
            item_count=response.item_count,
            receipt_lines=response.receipt_lines,
        ))

        return response
```

---

### 🔌 Step 6 — Register Observers in `main.py`

Create an `EventBus`, register all three observers, and inject the bus into `CheckoutUseCase`.

```python
from use_cases.events import EventBus
from infrastructure.loyalty_points_observer import LoyaltyPointsObserver
from infrastructure.stock_management_observer import StockManagementObserver
from infrastructure.email_receipt_observer import EmailReceiptObserver

event_bus = EventBus()
event_bus.subscribe(LoyaltyPointsObserver())
event_bus.subscribe(StockManagementObserver())
event_bus.subscribe(EmailReceiptObserver())

checkout_use_case = CheckoutUseCase(basket_repo, pricing_service, promotion_factory, event_bus)
```

Run `main.py` and confirm that after the receipt is printed, three observer messages follow.

> 💡 **Tip:** To verify the core claim of the Observer pattern, add a comment-out toggle: remove one observer registration and confirm the other two still fire, and that `CheckoutUseCase` required no change.

---

## 📦 Deliverable

1. 📄 `use_cases/events.py` — `CheckoutCompletedEvent` dataclass and `EventBus`
2. 📄 `infrastructure/loyalty_points_observer.py` — awards loyalty points
3. 📄 `infrastructure/stock_management_observer.py` — logs stock decrements
4. 📄 `infrastructure/email_receipt_observer.py` — simulates email dispatch
5. 📄 `use_cases/checkout_use_case.py` — publishes event after checkout; `EventBus` injected via constructor
6. 📄 `main.py` — three observers registered; adding a fourth requires only two new lines here

---

> 📡 *The Observer pattern decouples the event source from its consequences. The checkout flow does not need to know about loyalty points, stock, or email — it just announces that something happened.*
