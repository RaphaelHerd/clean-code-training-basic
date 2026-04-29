from decimal import Decimal
from typing import Protocol

from entities.basket import BasketItem


class PricingStrategy(Protocol):
    """Strategy interface: returns the effective unit price for a basket item."""

    def get_unit_price(self, item: BasketItem) -> Decimal: ...


class StandardPricingStrategy:
    """Returns the catalogue unit price unchanged."""

    def get_unit_price(self, item: BasketItem) -> Decimal:
        return item.product.unit_price


class ALDIWeeklySpecialStrategy:
    """Applies a 15 % discount to Bakery and Dairy items."""

    DISCOUNTED_CATEGORIES = {"Bakery", "Dairy"}
    DISCOUNT_RATE = Decimal("0.15")

    def get_unit_price(self, item: BasketItem) -> Decimal:
        if item.product.category in self.DISCOUNTED_CATEGORIES:
            return item.product.unit_price * (1 - self.DISCOUNT_RATE)
        return item.product.unit_price


class EmployeeDiscountStrategy:
    """Applies a flat 20 % discount to every item."""

    DISCOUNT_RATE = Decimal("0.20")

    def get_unit_price(self, item: BasketItem) -> Decimal:
        return item.product.unit_price * (1 - self.DISCOUNT_RATE)
