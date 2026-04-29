from entities.basket import Basket
from use_cases.repositories import BasketRepository
from use_cases.dto import CheckoutRequest, CheckoutResponse


class CheckoutUseCase:

    def __init__(self, basket_repository: BasketRepository) -> None:
        self._basket_repo = basket_repository

    def execute(self, request: CheckoutRequest) -> CheckoutResponse:
        basket = self._basket_repo.find_by_id(request.basket_id)

        if basket is None:
            raise ValueError(f"Basket '{request.basket_id}' not found")
        if not basket.items:
            raise ValueError("Cannot check out an empty basket")

        return CheckoutResponse(
            basket_id=basket.id,
            item_count=len(basket.items),
            total_price=basket.total_price,
            receipt_lines=[
                f"{item.product.name} x{item.quantity}  €{item.subtotal:.2f}"
                for item in basket.items
            ],
        )
