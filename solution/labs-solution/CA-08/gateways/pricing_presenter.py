from use_cases.pricing_models import PricingBreakdown


class PricingPresenter:
    def format_summary(self, breakdown: PricingBreakdown) -> str:
        lines = [
            f"  Subtotal:  €{breakdown.subtotal:.2f}",
            f"  Discount:  -€{breakdown.discount:.2f}",
            f"  VAT:       €{breakdown.tax:.2f}",
            f"  Total:     €{breakdown.total:.2f}",
        ]
        return "\n".join(lines)
