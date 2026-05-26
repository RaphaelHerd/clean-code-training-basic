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


def discount_policy_from_code(code: str) -> DiscountPolicy:
    policies: dict[str, DiscountPolicy] = {
        "PERCENT10": PercentageDiscount(Decimal("0.10")),
        "PERCENT20": PercentageDiscount(Decimal("0.20")),
        "STAFF": StaffDiscount(),
    }
    return policies.get(code, NoDiscount())
