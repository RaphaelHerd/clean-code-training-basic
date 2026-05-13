from use_cases.discount_policy import discount_policy_from_code
from use_cases.dto import CheckoutRequest, CheckoutResponse
from use_cases.pricing_interfaces import IPricingService
from use_cases.repositories import BasketRepository


class CheckoutUseCase:

    def __init__(
        self,
        basket_repository: BasketRepository,
        pricing_service: IPricingService,
    ) -> None:
        self._basket_repo = basket_repository
        self._pricing = pricing_service

    def execute(self, request: CheckoutRequest) -> CheckoutResponse:
        basket = self._basket_repo.find_by_id(request.basket_id)

        if basket is None:
            raise ValueError(f"Basket '{request.basket_id}' not found")
        if not basket.items:
            raise ValueError("Cannot check out an empty basket")

        discount_policy = discount_policy_from_code(request.discount_code)
        total = self._pricing.calculate_total(basket.items, discount_policy)

        return CheckoutResponse(
            basket_id=basket.id,
            item_count=len(basket.items),
            total_price=total,
            receipt_lines=[
                f"{item.product.name} x{item.quantity}  €{item.subtotal:.2f}"
                for item in basket.items
            ],
        )
