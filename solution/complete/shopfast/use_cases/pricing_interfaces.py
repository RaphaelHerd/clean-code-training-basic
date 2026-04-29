from abc import ABC, abstractmethod
from decimal import Decimal
from typing import Protocol

from use_cases.discount_policy import DiscountPolicy


class IBasketMutations(ABC):
    """Interface for basket mutation operations (CA-08 ISP split)."""

    @abstractmethod
    def add_item(self, basket, product, quantity): ...

    @abstractmethod
    def remove_item(self, basket, product_id): ...

    @abstractmethod
    def clear(self, basket): ...


class IBasketPricing(ABC):
    """Interface for basket pricing operations (CA-08 ISP split)."""

    @abstractmethod
    def calculate_total(self, basket): ...

    @abstractmethod
    def apply_discount(self, basket, policy): ...


class IPricingService(Protocol):
    """Protocol for pricing services injected into CheckoutUseCase (CA-10 DIP)."""

    def calculate_total(self, items: list, discount_policy: DiscountPolicy) -> Decimal: ...
