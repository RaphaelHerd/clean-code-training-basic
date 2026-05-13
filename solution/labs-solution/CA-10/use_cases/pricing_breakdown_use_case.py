from use_cases.discount_policy import discount_policy_from_code
from use_cases.dto import PricingBreakdownRequest, PricingBreakdownResponse
from use_cases.pricing_interfaces import IPricingService
from use_cases.repositories import BasketRepository


class PricingBreakdownUseCase:

    def __init__(
        self,
        basket_repository: BasketRepository,
        pricing_service: IPricingService,
    ) -> None:
        self._basket_repo = basket_repository
        self._pricing = pricing_service

    def execute(self, request: PricingBreakdownRequest) -> PricingBreakdownResponse:
        basket = self._basket_repo.find_by_id(request.basket_id)
        if basket is None:
            raise ValueError(f"Basket '{request.basket_id}' not found")
        if not basket.items:
            raise ValueError("Cannot price an empty basket")

        discount_policy = discount_policy_from_code(request.discount_code)
        breakdown = self._pricing.calculate_breakdown(basket.items, discount_policy)
        return PricingBreakdownResponse(
            basket_id=basket.id,
            subtotal=breakdown.subtotal,
            discount=breakdown.discount,
            tax=breakdown.tax,
            total=breakdown.total,
        )
