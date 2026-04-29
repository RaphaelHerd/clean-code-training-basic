from dataclasses import dataclass
from decimal import Decimal


@dataclass
class Product:
    """A grocery item ALDI sells."""

    id: str
    name: str
    unit_price: Decimal
    category: str
