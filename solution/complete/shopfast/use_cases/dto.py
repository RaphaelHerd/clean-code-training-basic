from dataclasses import dataclass, field
from decimal import Decimal


@dataclass
class AddToBasketRequest:
    """Input DTO for AddToBasketUseCase."""

    basket_id: str
    product_id: str
    quantity: int


@dataclass
class AddToBasketResponse:
    """Output DTO for AddToBasketUseCase."""

    basket_id: str
    item_count: int
    total_price: Decimal
    receipt_lines: list[str] = field(default_factory=list)


@dataclass
class CheckoutRequest:
    """Input DTO for CheckoutUseCase."""

    basket_id: str
    promotion_code: str = ""


@dataclass
class CheckoutResponse:
    """Output DTO for CheckoutUseCase."""

    basket_id: str
    item_count: int
    total_price: Decimal
    receipt_lines: list[str] = field(default_factory=list)
    promo_description: str = ""
    discount: Decimal = Decimal("0")


@dataclass
class PricingBreakdownRequest:
    """Input DTO for PricingBreakdownUseCase."""

    basket_id: str
    promotion_code: str = ""


@dataclass
class PricingBreakdownResponse:
    """Output DTO for PricingBreakdownUseCase."""

    basket_id: str
    subtotal: Decimal
    discount: Decimal
    tax: Decimal
    total: Decimal
