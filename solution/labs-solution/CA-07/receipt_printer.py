from decimal import Decimal


def print_receipt(
    receipt_lines: list[str],
    subtotal: Decimal,
    loyalty_discount: Decimal,
    tax: Decimal,
    total: Decimal,
) -> None:
    """Print the formatted receipt. The only module allowed to call print()."""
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
