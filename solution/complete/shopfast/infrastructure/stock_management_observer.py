from use_cases.events import CheckoutCompletedEvent


class StockManagementObserver:
    """Observer: logs a stock decrement for every line item after checkout."""

    def __call__(self, event: CheckoutCompletedEvent) -> None:
        print(f"[Stock]    Processing {event.item_count} line(s) for basket '{event.basket_id}'.")
        for line in event.receipt_lines:
            print(f"  [Stock]  Decrement: {line}")
