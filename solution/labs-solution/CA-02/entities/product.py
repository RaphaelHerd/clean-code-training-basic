from dataclasses import dataclass
from decimal import Decimal


@dataclass
class Product:
    id: str
    name: str
    unit_price: Decimal
    category: str
