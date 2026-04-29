"""
Shopping Cart - Simple Price Calculator
"""

def calculate_item_price(base_price, quantity, item_type):
    """Calculate price for a single item with discounts"""
    total = base_price * quantity

    if item_type == "book":
        total = total * 0.9  # 10% discount
    elif item_type == "electronics":
        total = total * 0.95  # 5% discount

    return total


def calculate_shipping(total_price):
    """Calculate shipping cost based on order total"""
    if total_price >= 100:
        return 0
    elif total_price >= 50:
        return 5.99
    else:
        return 9.99


def calculate_total_with_tax(base_price, quantity, item_type):
    """Calculate final price including tax"""
    total = base_price * quantity

    if item_type == "book":
        total = total * 0.9  # 10% discount
    elif item_type == "electronics":
        total = total * 0.95  # 5% discount

    tax = total * 0.19  # 19% VAT
    return total + tax
