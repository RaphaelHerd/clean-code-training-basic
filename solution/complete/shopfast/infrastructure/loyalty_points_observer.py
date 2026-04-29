from use_cases.events import CheckoutCompletedEvent


class LoyaltyPointsObserver:
    """Observer: awards one loyalty point per euro spent after checkout."""

    def __call__(self, event: CheckoutCompletedEvent) -> None:
        points = int(event.total_price)
        print(f"[Loyalty]  Awarded {points} points for basket '{event.basket_id}'.")
