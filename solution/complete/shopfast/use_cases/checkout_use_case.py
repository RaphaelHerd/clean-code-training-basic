from decimal import Decimal

from use_cases.discount_policy import NoDiscount
from use_cases.dto import CheckoutRequest, CheckoutResponse
from use_cases.events import CheckoutCompletedEvent, EventBus
from use_cases.pricing_interfaces import IPricingService
from use_cases.promotion_factory import PromotionFactory
from use_cases.repositories import BasketRepository


class CheckoutUseCase:
    """Validates the basket, applies pricing and promotion, publishes a checkout event."""

    def __init__(
        self,
        basket_repository: BasketRepository,
        pricing_service: IPricingService,
        promotion_factory: PromotionFactory,
        event_bus: EventBus,
    ) -> None:
        self._basket_repo = basket_repository
        self._pricing = pricing_service
        self._promo_factory = promotion_factory
        self._event_bus = event_bus

    def execute(self, request: CheckoutRequest) -> CheckoutResponse:
        """Run the checkout flow and return a receipt DTO."""
        basket = self._basket_repo.find_by_id(request.basket_id)

        if basket is None:
            raise ValueError(f"Basket '{request.basket_id}' not found")
        if not basket.items:
            raise ValueError("Cannot check out an empty basket")

        # PricingService applies the active strategy + VAT; NoDiscount keeps it clean here
        pre_promo_total = self._pricing.calculate_total(basket.items, NoDiscount())

        discount = Decimal("0")
        promo_description = ""

        if request.promotion_code:
            promotion = self._promo_factory.create(request.promotion_code)
            discount = promotion.apply(pre_promo_total)
            promo_description = promotion.description

        total = pre_promo_total - discount

        response = CheckoutResponse(
            basket_id=basket.id,
            item_count=len(basket.items),
            total_price=total,
            receipt_lines=[
                f"{item.product.name} x{item.quantity}  €{item.subtotal:.2f}"
                for item in basket.items
            ],
            promo_description=promo_description,
            discount=discount,
        )

        self._event_bus.publish(CheckoutCompletedEvent(
            basket_id=response.basket_id,
            total_price=response.total_price,
            item_count=response.item_count,
            receipt_lines=response.receipt_lines,
        ))

        return response
