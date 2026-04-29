from decimal import Decimal
from use_cases.discount_policy import DiscountPolicy
from use_cases.pricing_strategies import PricingStrategy

TAX_RATE = Decimal("0.19")


class PricingService:

    def __init__(self, strategy: PricingStrategy) -> None:
        self._strategy = strategy

    def calculate_total(self, items: list, discount_policy: DiscountPolicy) -> Decimal:
        subtotal = sum(
            self._strategy.get_unit_price(item) * item.quantity
            for item in items
        )
        discount = discount_policy.calculate_discount(subtotal)
        after_discount = subtotal - discount
        tax = after_discount * TAX_RATE
        return after_discount + tax
