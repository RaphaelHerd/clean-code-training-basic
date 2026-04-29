from entities.basket import Basket, BasketItem
from use_cases.repositories import BasketRepository, ProductRepository


class AddToBasketUseCase:

    def __init__(
        self,
        basket_repository: BasketRepository,
        product_repository: ProductRepository,
    ) -> None:
        self._basket_repo = basket_repository
        self._product_repo = product_repository

    def execute(self, basket_id: str, product_id: str, quantity: int) -> Basket:
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero")

        product = self._product_repo.find_by_id(product_id)
        if product is None:
            raise ValueError(f"Product '{product_id}' not found")

        basket = self._basket_repo.find_by_id(basket_id) or Basket(id=basket_id)
        basket.items.append(BasketItem(product=product, quantity=quantity))
        self._basket_repo.save(basket)
        return basket
