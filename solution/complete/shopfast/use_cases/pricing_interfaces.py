from decimal import Decimal
from typing import Protocol

from entities.basket import BasketItem
from use_cases.discount_policy import DiscountPolicy
from use_cases.pricing_models import PricingBreakdown


class IPricingService(Protocol):
    """Protocol for pricing services injected into CheckoutUseCase (CA-10 DIP)."""

    def calculate_total(
        self,
        items: list[BasketItem],
        discount_policy: DiscountPolicy,
    ) -> Decimal: ...

    def calculate_breakdown(
        self,
        items: list[BasketItem],
        discount_policy: DiscountPolicy,
    ) -> PricingBreakdown: ...
