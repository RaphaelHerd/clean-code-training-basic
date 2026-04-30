# basket_presenter_v2.py — PROVIDED STARTER FILE (Lab CA-09)
#
# A team member rewrote BasketPresenter from Lab CA-05 to make it
# "more extensible and future-proof". The output is identical to the original.
# Your task in Lab CA-09 is to identify and remove every YAGNI and KISS violation.
#
# Copy this file to gateways/basket_presenter.py and follow Step 0 in task.md
# BEFORE writing any replacement code.

from abc import ABC, abstractmethod
from decimal import Decimal
from typing import Any


class LocaleAwareDecimalRenderer:
    """Renders Decimal values in a locale-specific format.

    Currently only 'de-DE' is supported.
    Support for 'en-GB', 'fr-FR', and 'pl-PL' is planned for Q3.
    """

    SUPPORTED_LOCALES = ["de-DE"]

    def __init__(self, locale: str = "de-DE"):
        if locale not in self.SUPPORTED_LOCALES:
            raise ValueError(f"Unsupported locale: {locale}")
        self._locale = locale

    def render(self, value: Decimal) -> str:
        # Placeholder: real locale formatting not yet implemented.
        # For now, all locales fall through to the same format.
        return f"€{value:.2f}"


class AbstractTemplateFormatter(ABC):
    """Base class for all formatters following the Template Method pattern.

    Subclasses must implement format_header, format_body, and format_footer.
    The format() method assembles the parts in order.
    """

    @abstractmethod
    def format_header(self, data: Any) -> str: ...

    @abstractmethod
    def format_body(self, data: Any) -> str: ...

    @abstractmethod
    def format_footer(self, data: Any) -> str: ...

    def format(self, data: Any) -> str:
        return "\n".join([
            self.format_header(data),
            self.format_body(data),
            self.format_footer(data),
        ])


class FormatterStrategyRegistry:
    """Registry that maps string keys to AbstractTemplateFormatter instances.

    Allows runtime registration and resolution of formatters by name.
    """

    def __init__(self):
        self._formatters: dict[str, AbstractTemplateFormatter] = {}

    def register(self, key: str, formatter: AbstractTemplateFormatter) -> None:
        self._formatters[key] = formatter

    def resolve(self, key: str) -> AbstractTemplateFormatter:
        formatter = self._formatters.get(key)
        if formatter is None:
            raise KeyError(f"No formatter registered for key '{key}'")
        return formatter


class BasketSummaryFormatter(AbstractTemplateFormatter):

    def __init__(self):
        self._renderer = LocaleAwareDecimalRenderer(locale="de-DE")

    def format_header(self, data: Any) -> str:
        return "=== Your Basket ==="

    def format_body(self, data: Any) -> str:
        lines = []
        for item in data.items:
            price = item.product.unit_price * item.quantity
            lines.append(
                f"  {item.product.name} x{item.quantity}  {self._renderer.render(price)}"
            )
        return "\n".join(lines)

    def format_footer(self, data: Any) -> str:
        return f"Total: {self._renderer.render(data.total_price)}"


class ReceiptFormatter(AbstractTemplateFormatter):

    def __init__(self):
        self._renderer = LocaleAwareDecimalRenderer(locale="de-DE")

    def format_header(self, data: Any) -> str:
        return "=== ALDI ShopFast Receipt ==="

    def format_body(self, data: Any) -> str:
        lines = []
        for item in data.items:
            price = item.product.unit_price * item.quantity
            lines.append(
                f"  {item.product.name} x{item.quantity}  {self._renderer.render(price)}"
            )
        lines.append("──────────────────────────")
        return "\n".join(lines)

    def format_footer(self, data: Any) -> str:
        return (
            f"TOTAL:  {self._renderer.render(data.total_price)}\n"
            "Thank you for shopping at ALDI!"
        )


class BasketPresenter:

    def __init__(self):
        self._registry = FormatterStrategyRegistry()
        self._registry.register("basket-summary", BasketSummaryFormatter())
        self._registry.register("receipt", ReceiptFormatter())

    def format_basket(self, basket: Any) -> str:
        return self._registry.resolve("basket-summary").format(basket)

    def format_receipt(self, basket: Any) -> str:
        return self._registry.resolve("receipt").format(basket)
