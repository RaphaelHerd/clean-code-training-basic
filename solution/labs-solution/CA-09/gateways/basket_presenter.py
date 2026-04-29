from use_cases.dto import AddToBasketResponse, CheckoutResponse


class BasketPresenter:

    def format_basket(self, response: AddToBasketResponse) -> str:
        lines = ["=== Current Basket ==="]
        lines.extend(response.receipt_lines)
        lines.append("──────────────────────")
        lines.append(f"Total:  €{response.total_price:.2f}  ({response.item_count} items)")
        return "\n".join(lines)

    def format_receipt(self, response: CheckoutResponse) -> str:
        lines = ["=== ALDI ShopFast Receipt ==="]
        lines.extend(response.receipt_lines)
        lines.append("──────────────────────────")
        lines.append(f"TOTAL:  €{response.total_price:.2f}")
        lines.append("Thank you for shopping at ALDI!")
        return "\n".join(lines)
