from typing import Protocol
from decimal import Decimal
from entities.basket import BasketItem


class PricingStrategy(Protocol):
    def get_unit_price(self, item: BasketItem) -> Decimal: ...


class StandardPricingStrategy:
    def get_unit_price(self, item: BasketItem) -> Decimal:
        return item.product.unit_price


class ALDIWeeklySpecialStrategy:
    DISCOUNTED_CATEGORIES = {"Bakery", "Dairy"}
    DISCOUNT_RATE = Decimal("0.15")

    def get_unit_price(self, item: BasketItem) -> Decimal:
        if item.product.category in self.DISCOUNTED_CATEGORIES:
            return item.product.unit_price * (1 - self.DISCOUNT_RATE)
        return item.product.unit_price


class EmployeeDiscountStrategy:
    DISCOUNT_RATE = Decimal("0.20")

    def get_unit_price(self, item: BasketItem) -> Decimal:
        return item.product.unit_price * (1 - self.DISCOUNT_RATE)
