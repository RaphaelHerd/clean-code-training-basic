from decimal import Decimal

from use_cases.discount_policy import DiscountPolicy
from use_cases.pricing_strategies import PricingStrategy


class PricingService:
    """Calculates the VAT-inclusive basket total using an injected pricing strategy."""

    TAX_RATE = Decimal("0.19")

    def __init__(self, strategy: PricingStrategy) -> None:
        self._strategy = strategy

    def calculate_total(self, items: list, discount_policy: DiscountPolicy) -> Decimal:
        """Return subtotal after DiscountPolicy and VAT applied via the active strategy."""
        subtotal = sum(
            self._strategy.get_unit_price(item) * item.quantity
            for item in items
        )
        discount = discount_policy.calculate_discount(subtotal)
        after_discount = subtotal - discount
        tax = after_discount * self.TAX_RATE
        return after_discount + tax
