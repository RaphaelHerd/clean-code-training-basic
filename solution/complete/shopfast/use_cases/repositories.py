from abc import ABC, abstractmethod

from entities.basket import Basket
from entities.product import Product


class BasketRepository(ABC):
    """Abstract interface for basket persistence — implemented in infrastructure."""

    @abstractmethod
    def save(self, basket: Basket) -> None: ...

    @abstractmethod
    def find_by_id(self, basket_id: str) -> Basket | None: ...

    @abstractmethod
    def delete(self, basket_id: str) -> None: ...


class ProductRepository(ABC):
    """Abstract interface for product catalogue access — implemented in infrastructure."""

    @abstractmethod
    def find_by_id(self, product_id: str) -> Product | None: ...

    @abstractmethod
    def list_all(self) -> list[Product]: ...
