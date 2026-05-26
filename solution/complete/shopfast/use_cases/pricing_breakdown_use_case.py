from decimal import Decimal

from use_cases.discount_policy import NoDiscount
from use_cases.dto import PricingBreakdownRequest, PricingBreakdownResponse
from use_cases.pricing_interfaces import IPricingService
from use_cases.promotion_factory import PromotionFactory
from use_cases.repositories import BasketRepository


class PricingBreakdownUseCase:
    """Produces a pricing breakdown DTO without exposing PricingService to gateways."""

    def __init__(
        self,
        basket_repository: BasketRepository,
        pricing_service: IPricingService,
        promotion_factory: PromotionFactory,
    ) -> None:
        self._basket_repo = basket_repository
        self._pricing = pricing_service
        self._promo_factory = promotion_factory

    def execute(self, request: PricingBreakdownRequest) -> PricingBreakdownResponse:
        """Return the current basket's pricing breakdown."""
        basket = self._basket_repo.find_by_id(request.basket_id)
        if basket is None:
            raise ValueError(f"Basket '{request.basket_id}' not found")
        if not basket.items:
            raise ValueError("Cannot price an empty basket")

        breakdown = self._pricing.calculate_breakdown(basket.items, NoDiscount())
        promotion_discount = Decimal("0")

        if request.promotion_code:
            promotion = self._promo_factory.create(request.promotion_code)
            promotion_discount = promotion.apply(breakdown.total)

        return PricingBreakdownResponse(
            basket_id=basket.id,
            subtotal=breakdown.subtotal,
            discount=promotion_discount,
            tax=breakdown.tax,
            total=breakdown.total - promotion_discount,
        )
