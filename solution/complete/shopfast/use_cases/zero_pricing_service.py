from decimal import Decimal

from use_cases.discount_policy import DiscountPolicy


class ZeroPricingService:
    """Stub pricing service — always returns zero. Used to demonstrate IoC swapping."""

    def calculate_total(self, items: list, discount_policy: DiscountPolicy) -> Decimal:
        return Decimal("0")
