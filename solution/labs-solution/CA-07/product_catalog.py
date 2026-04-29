from decimal import Decimal

PRODUCTS = [
    {"id": "P001", "name": "ALDI Whole Milk 1L",    "price": Decimal("0.89"), "category": "Dairy"},
    {"id": "P002", "name": "ALDI Sourdough Bread",  "price": Decimal("1.49"), "category": "Bakery"},
    {"id": "P003", "name": "ALDI Orange Juice 1L",  "price": Decimal("1.19"), "category": "Beverages"},
    {"id": "P004", "name": "ALDI Cheddar 400g",     "price": Decimal("2.29"), "category": "Dairy"},
    {"id": "P005", "name": "ALDI Frozen Peas 900g", "price": Decimal("1.09"), "category": "Frozen"},
]


def find_product(product_id: str) -> dict:
    """Return the product dict for the given id, or raise ValueError."""
    product = next((p for p in PRODUCTS if p["id"] == product_id), None)
    if product is None:
        raise ValueError(f"Product '{product_id}' not found")
    return product
