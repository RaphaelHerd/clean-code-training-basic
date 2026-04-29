from decimal import Decimal
from use_cases.discount_policy import DiscountPolicy


class ZeroPricingService:
    """Stub pricing service that returns zero for any basket.
    Used to demonstrate dependency swapping — not for production use.
    """

    def calculate_total(self, items: list, discount_policy: DiscountPolicy) -> Decimal:
        return Decimal("0")
