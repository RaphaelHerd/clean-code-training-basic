from decimal import Decimal
from use_cases.discount_policy import DiscountPolicy

TAX_RATE = Decimal("0.19")


class PricingService:

    def calculate_total(self, items: list, discount_policy: DiscountPolicy) -> Decimal:
        subtotal = sum(item.product.unit_price * item.quantity for item in items)
        discount = discount_policy.calculate_discount(subtotal)
        after_discount = subtotal - discount
        tax = after_discount * TAX_RATE
        return after_discount + tax
