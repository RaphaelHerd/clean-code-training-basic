from dataclasses import dataclass
from decimal import Decimal
from typing import Callable


@dataclass
class CheckoutCompletedEvent:
    """Published by CheckoutUseCase after a successful checkout."""

    basket_id: str
    total_price: Decimal
    item_count: int
    receipt_lines: list[str]


class EventBus:
    """Simple synchronous event bus: subscribers are called in registration order."""

    def __init__(self) -> None:
        self._handlers: list[Callable[[CheckoutCompletedEvent], None]] = []

    def subscribe(self, handler: Callable[[CheckoutCompletedEvent], None]) -> None:
        """Register a callable that will be invoked on every published event."""
        self._handlers.append(handler)

    def publish(self, event: CheckoutCompletedEvent) -> None:
        """Invoke all registered handlers with the event."""
        for handler in self._handlers:
            handler(event)
