from __future__ import annotations

from entities.basket import Basket
from use_cases.repositories import BasketRepository


class SingletonBasketRepository(BasketRepository):
    """Singleton: guarantees a single shared in-memory store across all callers.

    Uses __new__ so the _baskets dict is initialised exactly once regardless of
    how many times the constructor is called.
    Call reset() between unit tests to clear the shared state.
    """

    _instance: "SingletonBasketRepository | None" = None

    def __new__(cls) -> "SingletonBasketRepository":
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._baskets = {}
        return cls._instance

    def save(self, basket: Basket) -> None:
        self._baskets[basket.id] = basket

    def find_by_id(self, basket_id: str) -> Basket | None:
        return self._baskets.get(basket_id)

    def delete(self, basket_id: str) -> None:
        self._baskets.pop(basket_id, None)

    @classmethod
    def reset(cls) -> None:
        """Clear the singleton instance — use in tests only."""
        cls._instance = None
