from decimal import Decimal


class ReceiptBuilder:
    """Builder: assembles a receipt string step by step via a fluent interface."""

    def __init__(self) -> None:
        self._parts: list[str] = []

    def add_header(self) -> "ReceiptBuilder":
        """Append the receipt header line."""
        self._parts.append("=== ALDI ShopFast Receipt ===")
        return self

    def add_items(self, receipt_lines: list[str]) -> "ReceiptBuilder":
        """Append all item lines from the response DTO."""
        self._parts.extend(receipt_lines)
        return self

    def add_separator(self) -> "ReceiptBuilder":
        """Append a horizontal separator."""
        self._parts.append("-" * 26)
        return self

    def add_promotion(self, description: str, discount: Decimal) -> "ReceiptBuilder":
        """Append a discount line for an applied promotion."""
        self._parts.append(f"  {description}:  -€{discount:.2f}")
        return self

    def add_total(self, total: Decimal) -> "ReceiptBuilder":
        """Append the final total line."""
        self._parts.append(f"TOTAL:  €{total:.2f}")
        return self

    def add_sign_off(self) -> "ReceiptBuilder":
        """Append the closing thank-you line."""
        self._parts.append("Thank you for shopping at ALDI!")
        return self

    def build(self) -> str:
        """Return the assembled receipt as a single string."""
        return "\n".join(self._parts)
