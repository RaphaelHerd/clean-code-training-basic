from __future__ import annotations

from decimal import Decimal

from entities.product import Product
from use_cases.repositories import ProductRepository


class InMemoryProductRepository(ProductRepository):
    """Pre-seeded in-memory product catalogue with five real ALDI products."""

    def __init__(self) -> None:
        self._products: dict[str, Product] = {
            p.id: p for p in [
                Product("P001", "ALDI Whole Milk 1L",    Decimal("0.89"), "Dairy"),
                Product("P002", "ALDI Sourdough Bread",  Decimal("1.49"), "Bakery"),
                Product("P003", "ALDI Orange Juice 1L",  Decimal("1.19"), "Beverages"),
                Product("P004", "ALDI Cheddar 400g",     Decimal("2.29"), "Dairy"),
                Product("P005", "ALDI Frozen Peas 900g", Decimal("1.09"), "Frozen"),
            ]
        }

    def find_by_id(self, product_id: str) -> Product | None:
        return self._products.get(product_id)

    def list_all(self) -> list[Product]:
        return list(self._products.values())
