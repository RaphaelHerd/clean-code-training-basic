from decimal import Decimal

from entities.basket import BasketItem
from use_cases.discount_policy import DiscountPolicy
from use_cases.pricing_models import PricingBreakdown


class ZeroPricingService:
    """Stub pricing service that returns zero for any basket.
    Used to demonstrate dependency swapping — not for production use.
    """

    def calculate_total(
        self,
        items: list[BasketItem],
        discount_policy: DiscountPolicy,
    ) -> Decimal:
        return Decimal("0")

    def calculate_breakdown(
        self,
        items: list[BasketItem],
        discount_policy: DiscountPolicy,
    ) -> PricingBreakdown:
        return PricingBreakdown(
            subtotal=Decimal("0"),
            discount=Decimal("0"),
            tax=Decimal("0"),
            total=Decimal("0"),
        )
