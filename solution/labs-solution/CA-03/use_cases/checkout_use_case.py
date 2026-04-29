from entities.basket import Basket
from use_cases.repositories import BasketRepository


class CheckoutUseCase:

    def __init__(self, basket_repository: BasketRepository) -> None:
        self._basket_repo = basket_repository

    def execute(self, basket_id: str) -> Basket:
        basket = self._basket_repo.find_by_id(basket_id)

        if basket is None:
            raise ValueError(f"Basket '{basket_id}' not found")
        if not basket.items:
            raise ValueError("Cannot check out an empty basket")

        return basket
