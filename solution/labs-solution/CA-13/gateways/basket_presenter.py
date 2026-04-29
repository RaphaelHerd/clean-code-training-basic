from use_cases.dto import AddToBasketResponse, CheckoutResponse
from gateways.receipt_builder import ReceiptBuilder


class BasketPresenter:

    def format_basket(self, response: AddToBasketResponse) -> str:
        lines = ["=== Current Basket ==="]
        lines.extend(response.receipt_lines)
        lines.append("──────────────────────")
        lines.append(f"Total:  €{response.total_price:.2f}  ({response.item_count} items)")
        return "\n".join(lines)

    def format_receipt(self, response: CheckoutResponse) -> str:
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
