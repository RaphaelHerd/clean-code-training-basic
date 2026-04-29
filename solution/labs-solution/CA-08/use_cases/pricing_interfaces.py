from abc import ABC, abstractmethod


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
