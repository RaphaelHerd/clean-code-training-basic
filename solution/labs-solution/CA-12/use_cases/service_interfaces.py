from typing import Protocol
from use_cases.dto import (
    AddToBasketRequest, AddToBasketResponse,
    CheckoutRequest, CheckoutResponse,
    PricingBreakdownRequest, PricingBreakdownResponse,
)
from entities.product import Product


class IProductService(Protocol):
    def get_product(self, product_id: str) -> Product | None: ...
    def list_products(self) -> list[Product]: ...


class ICheckoutService(Protocol):
    def add_to_basket(self, request: AddToBasketRequest) -> AddToBasketResponse: ...
    def checkout(self, request: CheckoutRequest) -> CheckoutResponse: ...
    def get_pricing_breakdown(
        self,
        request: PricingBreakdownRequest,
    ) -> PricingBreakdownResponse: ...
