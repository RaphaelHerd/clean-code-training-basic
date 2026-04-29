from decimal import Decimal


class PricingPresenter:

    def format_summary(
        self,
        subtotal: Decimal,
        discount: Decimal,
        tax: Decimal,
        total: Decimal,
    ) -> str:
        lines = [
            f"  Subtotal:  €{subtotal:.2f}",
            f"  Discount:  -€{discount:.2f}",
            f"  VAT:       €{tax:.2f}",
            f"  Total:     €{total:.2f}",
        ]
        return "\n".join(lines)
