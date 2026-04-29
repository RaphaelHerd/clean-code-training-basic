from decimal import Decimal

BULK_THRESHOLD = 3
BULK_DISCOUNT_RATE = Decimal("0.10")
LOYALTY_DISCOUNT_RATE = Decimal("0.05")
VAT_RATE = Decimal("0.19")


def calculate_line_price(unit_price: Decimal, quantity: int) -> tuple[Decimal, bool]:
    """Return (line_price, bulk_discount_applied)."""
    line_price = unit_price * quantity
    if quantity >= BULK_THRESHOLD:
        return line_price * (1 - BULK_DISCOUNT_RATE), True
    return line_price, False


def calculate_totals(subtotal: Decimal) -> tuple[Decimal, Decimal, Decimal]:
    """Return (loyalty_discount, tax, total)."""
    loyalty_discount = subtotal * LOYALTY_DISCOUNT_RATE
    after_loyalty = subtotal - loyalty_discount
    tax = after_loyalty * VAT_RATE
    total = after_loyalty + tax
    return loyalty_discount, tax, total
