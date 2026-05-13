from __future__ import annotations

import datetime

from entities.basket import Basket
from use_cases.repositories import BasketRepository


class LoggingBasketRepository(BasketRepository):
    """Proxy: intercepts every BasketRepository call and logs a timestamped audit line.

    Wraps any BasketRepository implementation transparently — callers see only
    the BasketRepository interface and are unaware of the logging layer.
    """

    def __init__(self, wrapped: BasketRepository) -> None:
        self._wrapped = wrapped

    def save(self, basket: Basket) -> None:
        self._log(f"save    basket_id={basket.id!r}  items={len(basket.items)}")
        self._wrapped.save(basket)

    def find_by_id(self, basket_id: str) -> Basket | None:
        result = self._wrapped.find_by_id(basket_id)
        status = "HIT" if result is not None else "MISS"
        self._log(f"find    basket_id={basket_id!r}  [{status}]")
        return result

    def delete(self, basket_id: str) -> None:
        self._log(f"delete  basket_id={basket_id!r}")
        self._wrapped.delete(basket_id)

    def _log(self, message: str) -> None:
        timestamp = datetime.datetime.now().strftime("%H:%M:%S.%f")[:-3]
        print(f"[BasketRepo] {timestamp}  {message}")
