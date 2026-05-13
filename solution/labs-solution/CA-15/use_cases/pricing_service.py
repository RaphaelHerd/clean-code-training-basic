from decimal import Decimal

from entities.basket import BasketItem
from use_cases.discount_policy import DiscountPolicy
from use_cases.pricing_models import PricingBreakdown
from use_cases.pricing_strategies import PricingStrategy


class PricingService:
    TAX_RATE = Decimal("0.19")

    def __init__(self, strategy: PricingStrategy) -> None:
        self._strategy = strategy

    def calculate_breakdown(
        self,
        items: list[BasketItem],
        discount_policy: DiscountPolicy,
    ) -> PricingBreakdown:
        subtotal = sum(
            (self._strategy.get_unit_price(item) * item.quantity for item in items),
            Decimal("0"),
        )
        discount = discount_policy.calculate_discount(subtotal)
        after_discount = subtotal - discount
        tax = after_discount * self.TAX_RATE
        total = after_discount + tax
        return PricingBreakdown(
            subtotal=subtotal,
            discount=discount,
            tax=tax,
            total=total,
        )

    def calculate_total(
        self,
        items: list[BasketItem],
        discount_policy: DiscountPolicy,
    ) -> Decimal:
        return self.calculate_breakdown(items, discount_policy).total
