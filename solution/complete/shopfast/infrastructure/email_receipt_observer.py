from use_cases.events import CheckoutCompletedEvent


class EmailReceiptObserver:
    """Observer: simulates sending a receipt email after checkout."""

    def __call__(self, event: CheckoutCompletedEvent) -> None:
        print(
            f"[Email]    Sending receipt for basket '{event.basket_id}'"
            f" (total: €{event.total_price:.2f})."
        )
