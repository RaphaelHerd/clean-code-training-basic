from abc import ABC, abstractmethod
from typing import Protocol
from decimal import Decimal
from use_cases.discount_policy import DiscountPolicy


class IBasketMutations(ABC):
    @abstractmethod
    def add_item(self, basket, product, quantity): ...

    @abstractmethod
    def remove_item(self, basket, product_id): ...

    @abstractmethod
    def clear(self, basket): ...


class IBasketPricing(ABC):
    @abstractmethod
    def calculate_total(self, basket): ...

    @abstractmethod
    def apply_discount(self, basket, policy): ...


class IPricingService(Protocol):
    def calculate_total(
        self, items: list, discount_policy: DiscountPolicy
    ) -> Decimal: ...
