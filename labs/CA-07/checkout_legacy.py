# checkout_legacy.py — PROVIDED STARTER FILE
#
# This is the original ALDI checkout script that ShopFast is replacing.
# It was written quickly to meet a deadline and never refactored.
# Your task in Lab C-01 is to identify the concerns and separate them.

from decimal import Decimal

PRODUCTS = [
    {"id": "P001", "name": "ALDI Whole Milk 1L",    "price": Decimal("0.89"), "category": "Dairy"},
    {"id": "P002", "name": "ALDI Sourdough Bread",  "price": Decimal("1.49"), "category": "Bakery"},
    {"id": "P003", "name": "ALDI Orange Juice 1L",  "price": Decimal("1.19"), "category": "Beverages"},
    {"id": "P004", "name": "ALDI Cheddar 400g",     "price": Decimal("2.29"), "category": "Dairy"},
    {"id": "P005", "name": "ALDI Frozen Peas 900g", "price": Decimal("1.09"), "category": "Frozen"},
]


def process_checkout(basket_items):
    print("=== ALDI ShopFast Checkout ===")
    subtotal = Decimal("0")
    receipt_lines = []

    for item in basket_items:
        # ── concern 1: product lookup ─────────────────────────────────────
        product = next((p for p in PRODUCTS if p["id"] == item["product_id"]), None)
        if product is None:
            print(f"ERROR: Product '{item['product_id']}' not found. Aborting.")
            return None

        qty = item["quantity"]

        # ── concern 2: line price calculation ────────────────────────────
        line_price = product["price"] * qty

        # bulk discount: 10 % off when buying 3 or more of the same item
        if qty >= 3:
            line_price *= Decimal("0.90")
            receipt_lines.append(
                f"  {product['name']} x{qty}  €{line_price:.2f}  (bulk discount)"
            )
        else:
            receipt_lines.append(f"  {product['name']} x{qty}  €{line_price:.2f}")

        subtotal += line_price

    # ── concern 3: loyalty card discount ─────────────────────────────────
    loyalty_discount = subtotal * Decimal("0.05")
    after_loyalty = subtotal - loyalty_discount

    # ── concern 4: VAT ───────────────────────────────────────────────────
    tax = after_loyalty * Decimal("0.19")
    total = after_loyalty + tax

    # ── concern 5: receipt output ─────────────────────────────────────────
    print("\n".join(receipt_lines))
    print(f"\n  Subtotal:          €{subtotal:.2f}")
    print(f"  Loyalty discount:  -€{loyalty_discount:.2f}")
    print(f"  VAT (19 %):        €{tax:.2f}")
    print(f"  ───────────────────────────")
    print(f"  TOTAL:             €{total:.2f}")
    print("\nThank you for shopping at ALDI!")
    return total


if __name__ == "__main__":
    order = [
        {"product_id": "P001", "quantity": 2},
        {"product_id": "P002", "quantity": 1},
        {"product_id": "P004", "quantity": 3},
    ]
    process_checkout(order)
