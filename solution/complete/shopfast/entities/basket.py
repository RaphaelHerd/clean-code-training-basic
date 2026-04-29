from dataclasses import dataclass, field
from decimal import Decimal

from entities.product import Product


@dataclass
class BasketItem:
    """A product placed in a basket with a chosen quantity."""

    product: Product
    quantity: int

    @property
    def subtotal(self) -> Decimal:
        """Catalogue price × quantity (pre-VAT, pre-discount)."""
        return self.product.unit_price * self.quantity


@dataclass
class Basket:
    """The customer's current selection of items."""

    id: str
    items: list[BasketItem] = field(default_factory=list)

    @property
    def total_price(self) -> Decimal:
        """Sum of all item subtotals at catalogue prices."""
        return sum((item.subtotal for item in self.items), Decimal("0"))
