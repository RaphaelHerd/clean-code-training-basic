from abc import ABC, abstractmethod
from decimal import Decimal


class DiscountPolicy(ABC):
    """Strategy interface for discount calculation within PricingService."""

    @abstractmethod
    def calculate_discount(self, subtotal: Decimal) -> Decimal: ...


class NoDiscount(DiscountPolicy):
    """Null object: returns zero discount."""

    def calculate_discount(self, subtotal: Decimal) -> Decimal:
        return Decimal("0")


class PercentageDiscount(DiscountPolicy):
    """Applies a configurable percentage discount to the subtotal."""

    def __init__(self, rate: Decimal) -> None:
        self._rate = rate

    def calculate_discount(self, subtotal: Decimal) -> Decimal:
        return subtotal * self._rate


class StaffDiscount(DiscountPolicy):
    """Fixed 15 % staff discount."""

    RATE = Decimal("0.15")

    def calculate_discount(self, subtotal: Decimal) -> Decimal:
        return subtotal * self.RATE
