from dataclasses import dataclass, field
from decimal import Decimal
from entities.product import Product


@dataclass
class BasketItem:
    product: Product
    quantity: int

    @property
    def subtotal(self) -> Decimal:
        return self.product.unit_price * self.quantity


@dataclass
class Basket:
    id: str
    items: list[BasketItem] = field(default_factory=list)

    @property
    def total_price(self) -> Decimal:
        return sum((item.subtotal for item in self.items), Decimal("0"))
