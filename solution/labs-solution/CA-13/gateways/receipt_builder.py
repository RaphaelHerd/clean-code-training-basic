from decimal import Decimal


class ReceiptBuilder:

    def __init__(self) -> None:
        self._parts: list[str] = []

    def add_header(self) -> "ReceiptBuilder":
        self._parts.append("=== ALDI ShopFast Receipt ===")
        return self

    def add_items(self, receipt_lines: list[str]) -> "ReceiptBuilder":
        self._parts.extend(receipt_lines)
        return self

    def add_separator(self) -> "ReceiptBuilder":
        self._parts.append("──────────────────────────")
        return self

    def add_promotion(self, description: str, discount: Decimal) -> "ReceiptBuilder":
        self._parts.append(f"  {description}:  -€{discount:.2f}")
        return self

    def add_total(self, total: Decimal) -> "ReceiptBuilder":
        self._parts.append(f"TOTAL:  €{total:.2f}")
        return self

    def add_sign_off(self) -> "ReceiptBuilder":
        self._parts.append("Thank you for shopping at ALDI!")
        return self

    def build(self) -> str:
        return "\n".join(self._parts)
