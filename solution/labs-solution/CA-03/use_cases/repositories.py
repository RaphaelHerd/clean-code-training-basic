from abc import ABC, abstractmethod
from entities.basket import Basket
from entities.product import Product


class BasketRepository(ABC):

    @abstractmethod
    def save(self, basket: Basket) -> None: ...

    @abstractmethod
    def find_by_id(self, basket_id: str) -> Basket | None: ...

    @abstractmethod
    def delete(self, basket_id: str) -> None: ...


class ProductRepository(ABC):

    @abstractmethod
    def find_by_id(self, product_id: str) -> Product | None: ...

    @abstractmethod
    def list_all(self) -> list[Product]: ...
