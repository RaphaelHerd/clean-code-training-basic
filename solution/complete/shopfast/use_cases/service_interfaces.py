from typing import Protocol

from entities.product import Product
from use_cases.dto import (
    AddToBasketRequest,
    AddToBasketResponse,
    CheckoutRequest,
    CheckoutResponse,
    PricingBreakdownRequest,
    PricingBreakdownResponse,
)


class IProductService(Protocol):
    """Service contract for product catalogue operations."""

    def get_product(self, product_id: str) -> Product | None: ...

    def list_products(self) -> list[Product]: ...


class ICheckoutService(Protocol):
    """Service contract for basket and checkout operations."""

    def add_to_basket(self, request: AddToBasketRequest) -> AddToBasketResponse: ...

    def checkout(self, request: CheckoutRequest) -> CheckoutResponse: ...

    def get_pricing_breakdown(
        self,
        request: PricingBreakdownRequest,
    ) -> PricingBreakdownResponse: ...
