from use_cases.events import CheckoutCompletedEvent


class EmailReceiptObserver:

    def __call__(self, event: CheckoutCompletedEvent) -> None:
        print(
            f"[Email] Sending receipt for basket '{event.basket_id}'"
            f" (total: €{event.total_price:.2f})."
        )
