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
