from abc import ABC, abstractmethod
from decimal import Decimal


class DiscountPolicy(ABC):

    @abstractmethod
    def calculate_discount(self, subtotal: Decimal) -> Decimal: ...


class NoDiscount(DiscountPolicy):
    def calculate_discount(self, subtotal: Decimal) -> Decimal:
        return Decimal("0")


class PercentageDiscount(DiscountPolicy):
    def __init__(self, rate: Decimal) -> None:
        self._rate = rate

    def calculate_discount(self, subtotal: Decimal) -> Decimal:
        return subtotal * self._rate


class StaffDiscount(DiscountPolicy):
    RATE = Decimal("0.15")

    def calculate_discount(self, subtotal: Decimal) -> Decimal:
        return subtotal * self.RATE
