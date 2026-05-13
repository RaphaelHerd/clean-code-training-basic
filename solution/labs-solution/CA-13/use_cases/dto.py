from dataclasses import dataclass, field
from decimal import Decimal


@dataclass
class AddToBasketRequest:
    basket_id: str
    product_id: str
    quantity: int


@dataclass
class AddToBasketResponse:
    basket_id: str
    item_count: int
    total_price: Decimal
    receipt_lines: list[str] = field(default_factory=list)


@dataclass
class CheckoutRequest:
    basket_id: str
    promotion_code: str = ""


@dataclass
class CheckoutResponse:
    basket_id: str
    item_count: int
    total_price: Decimal
    receipt_lines: list[str] = field(default_factory=list)
    promo_description: str = ""
    discount: Decimal = Decimal("0")


@dataclass
class PricingBreakdownRequest:
    basket_id: str
    promotion_code: str = ""


@dataclass
class PricingBreakdownResponse:
    basket_id: str
    subtotal: Decimal
    discount: Decimal
    tax: Decimal
    total: Decimal
