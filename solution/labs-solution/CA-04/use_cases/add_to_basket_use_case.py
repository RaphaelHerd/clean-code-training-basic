from entities.basket import Basket, BasketItem
from use_cases.repositories import BasketRepository, ProductRepository
from use_cases.dto import AddToBasketRequest, AddToBasketResponse


class AddToBasketUseCase:

    def __init__(
        self,
        basket_repository: BasketRepository,
        product_repository: ProductRepository,
    ) -> None:
        self._basket_repo = basket_repository
        self._product_repo = product_repository

    def execute(self, request: AddToBasketRequest) -> AddToBasketResponse:
        if request.quantity <= 0:
            raise ValueError("Quantity must be greater than zero")

        product = self._product_repo.find_by_id(request.product_id)
        if product is None:
            raise ValueError(f"Product '{request.product_id}' not found")

        basket = self._basket_repo.find_by_id(request.basket_id) or Basket(id=request.basket_id)
        basket.items.append(BasketItem(product=product, quantity=request.quantity))
        self._basket_repo.save(basket)

        return AddToBasketResponse(
            basket_id=basket.id,
            item_count=len(basket.items),
            total_price=basket.total_price,
            receipt_lines=[
                f"{item.product.name} x{item.quantity}  €{item.subtotal:.2f}"
                for item in basket.items
            ],
        )
