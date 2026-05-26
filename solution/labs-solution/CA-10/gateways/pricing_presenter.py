from use_cases.dto import PricingBreakdownResponse


class PricingPresenter:
    def format_summary(self, response: PricingBreakdownResponse) -> str:
        lines = [
            f"  Subtotal:  €{response.subtotal:.2f}",
            f"  Discount:  -€{response.discount:.2f}",
            f"  VAT:       €{response.tax:.2f}",
            f"  Total:     €{response.total:.2f}",
        ]
        return "\n".join(lines)
