from decimal import Decimal
from product_catalog import find_product
from price_engine import calculate_line_price, calculate_totals
from receipt_printer import print_receipt


def process_checkout(basket: list[dict]) -> None:
    """Thin coordinator: delegates to focused modules for each concern."""
    subtotal = Decimal("0")
    receipt_lines = []

    for entry in basket:
        product = find_product(entry["product_id"])
        line_price, bulk_applied = calculate_line_price(product["price"], entry["quantity"])
        subtotal += line_price
        tag = " (bulk discount)" if bulk_applied else ""
        receipt_lines.append(
            f"  {product['name']} x{entry['quantity']}  €{line_price:.2f}{tag}"
        )

    loyalty_discount, tax, total = calculate_totals(subtotal)
    print_receipt(receipt_lines, subtotal, loyalty_discount, tax, total)


if __name__ == "__main__":
    sample_basket = [
        {"product_id": "P001", "quantity": 4},
        {"product_id": "P002", "quantity": 1},
        {"product_id": "P004", "quantity": 2},
    ]
    process_checkout(sample_basket)
