from use_cases.add_to_basket_use_case import AddToBasketUseCase
from use_cases.checkout_use_case import CheckoutUseCase
from use_cases.dto import (
    AddToBasketRequest,
    AddToBasketResponse,
    CheckoutRequest,
    CheckoutResponse,
    PricingBreakdownRequest,
    PricingBreakdownResponse,
)
from use_cases.pricing_breakdown_use_case import PricingBreakdownUseCase


class CheckoutService:
    """Satisfies ICheckoutService by wrapping AddToBasketUseCase and CheckoutUseCase."""

    def __init__(
        self,
        add_use_case: AddToBasketUseCase,
        checkout_use_case: CheckoutUseCase,
        pricing_breakdown_use_case: PricingBreakdownUseCase,
    ) -> None:
        self._add = add_use_case
        self._checkout = checkout_use_case
        self._pricing_breakdown = pricing_breakdown_use_case

    def add_to_basket(self, request: AddToBasketRequest) -> AddToBasketResponse:
        return self._add.execute(request)

    def checkout(self, request: CheckoutRequest) -> CheckoutResponse:
        return self._checkout.execute(request)

    def get_pricing_breakdown(
        self,
        request: PricingBreakdownRequest,
    ) -> PricingBreakdownResponse:
        return self._pricing_breakdown.execute(request)
