from use_cases.dto import PricingBreakdownResponse


class PricingPresenter:
    """Formats a pricing summary breakdown for display (SRP split from PricingService)."""

    def format_summary(self, response: PricingBreakdownResponse) -> str:
        """Return a formatted multi-line pricing breakdown."""
        lines = [
            f"  Subtotal:  €{response.subtotal:.2f}",
            f"  Discount:  -€{response.discount:.2f}",
            f"  VAT:       €{response.tax:.2f}",
            f"  Total:     €{response.total:.2f}",
        ]
        return "\n".join(lines)
