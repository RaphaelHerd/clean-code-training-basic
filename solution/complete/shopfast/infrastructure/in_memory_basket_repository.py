from __future__ import annotations

from entities.basket import Basket
from use_cases.repositories import BasketRepository


class InMemoryBasketRepository(BasketRepository):
    """Plain dictionary-backed basket store. Baskets are lost when the process exits."""

    def __init__(self) -> None:
        self._baskets: dict[str, Basket] = {}

    def save(self, basket: Basket) -> None:
        self._baskets[basket.id] = basket

    def find_by_id(self, basket_id: str) -> Basket | None:
        return self._baskets.get(basket_id)

    def delete(self, basket_id: str) -> None:
        self._baskets.pop(basket_id, None)
