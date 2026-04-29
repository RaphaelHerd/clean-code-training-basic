from use_cases.dto import AddToBasketResponse, CheckoutResponse
from gateways.receipt_builder import ReceiptBuilder


class BasketPresenter:
    """Formats use case response DTOs into display strings for the CLI."""

    def format_basket(self, response: AddToBasketResponse) -> str:
        """Return a formatted current-basket summary."""
        lines = ["=== Current Basket ==="]
        lines.extend(response.receipt_lines)
        lines.append("-" * 22)
        lines.append(f"Total:  €{response.total_price:.2f}  ({response.item_count} items)")
        return "\n".join(lines)

    def format_receipt(self, response: CheckoutResponse) -> str:
        """Return a formatted checkout receipt using the ReceiptBuilder."""
        builder = (
            ReceiptBuilder()
            .add_header()
            .add_items(response.receipt_lines)
            .add_separator()
        )
        if response.discount:
            builder.add_promotion(response.promo_description, response.discount)
        builder.add_total(response.total_price)
        builder.add_sign_off()
        return builder.build()
