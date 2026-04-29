"""Legacy checkout monolith — provided source for Lab CA-07. Do not modify.

This file intentionally mixes five concerns in a single function:
product lookup, line-price calculation, bulk discount, VAT, and receipt printing.
Your task is to identify and extract each concern into its own module.
"""
from decimal import Decimal

PRODUCTS = [
    {"id": "P001", "name": "ALDI Whole Milk 1L",    "price": Decimal("0.89"), "category": "Dairy"},
    {"id": "P002", "name": "ALDI Sourdough Bread",  "price": Decimal("1.49"), "category": "Bakery"},
    {"id": "P003", "name": "ALDI Orange Juice 1L",  "price": Decimal("1.19"), "category": "Beverages"},
    {"id": "P004", "name": "ALDI Cheddar 400g",     "price": Decimal("2.29"), "category": "Dairy"},
    {"id": "P005", "name": "ALDI Frozen Peas 900g", "price": Decimal("1.09"), "category": "Frozen"},
]

BULK_THRESHOLD = 3
BULK_DISCOUNT_RATE = Decimal("0.10")
LOYALTY_DISCOUNT_RATE = Decimal("0.05")
VAT_RATE = Decimal("0.19")


def process_checkout(basket: list[dict]) -> None:
    subtotal = Decimal("0")
    receipt_lines = []

    for entry in basket:
        product_id = entry["product_id"]
        quantity = entry["quantity"]

        product = next((p for p in PRODUCTS if p["id"] == product_id), None)
        if product is None:
            raise ValueError(f"Product '{product_id}' not found")

        line_price = product["price"] * quantity
        bulk_applied = False
        if quantity >= BULK_THRESHOLD:
            line_price = line_price * (1 - BULK_DISCOUNT_RATE)
            bulk_applied = True

        subtotal += line_price
        tag = " (bulk discount)" if bulk_applied else ""
        receipt_lines.append(f"  {product['name']} x{quantity}  €{line_price:.2f}{tag}")

    loyalty_discount = subtotal * LOYALTY_DISCOUNT_RATE
    after_loyalty = subtotal - loyalty_discount
    tax = after_loyalty * VAT_RATE
    total = after_loyalty + tax

    print("=" * 40)
    print("ALDI ShopFast — Legacy Checkout")
    print("=" * 40)
    for line in receipt_lines:
        print(line)
    print("-" * 40)
    print(f"  Subtotal:         €{subtotal:.2f}")
    print(f"  Loyalty discount: -€{loyalty_discount:.2f}")
    print(f"  VAT (19%):        €{tax:.2f}")
    print(f"  TOTAL:            €{total:.2f}")
    print("=" * 40)
    print("Thank you for shopping at ALDI!")


if __name__ == "__main__":
    sample_basket = [
        {"product_id": "P001", "quantity": 4},
        {"product_id": "P002", "quantity": 1},
        {"product_id": "P004", "quantity": 2},
    ]
    process_checkout(sample_basket)
