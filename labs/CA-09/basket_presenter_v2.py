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

from use_cases.dto import AddToBasketResponse, CheckoutResponse


class LocaleAwareDecimalRenderer:
    """Renders Decimal values in a locale-specific format.

    Currently only 'de-DE' is supported.
    Support for 'en-GB', 'fr-FR', and 'pl-PL' is planned for Q3.
    """

    SUPPORTED_LOCALES = ["de-DE"]

    def __init__(self, locale: str = "de-DE") -> None:
        if locale not in self.SUPPORTED_LOCALES:
            raise ValueError(f"Unsupported locale: {locale}")
        self._locale = locale

    def render(self, value: Decimal) -> str:
        # Placeholder: real locale formatting is not implemented.
        return f"€{value:.2f}"


class AbstractTemplateFormatter(ABC):
    """Base class for all formatters following the Template Method pattern."""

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
    """Registry that maps string keys to formatter instances."""

    def __init__(self) -> None:
        self._formatters: dict[str, AbstractTemplateFormatter] = {}

    def register(self, key: str, formatter: AbstractTemplateFormatter) -> None:
        self._formatters[key] = formatter

    def resolve(self, key: str) -> AbstractTemplateFormatter:
        formatter = self._formatters.get(key)
        if formatter is None:
            raise KeyError(f"No formatter registered for key '{key}'")
        return formatter


class BasketSummaryFormatter(AbstractTemplateFormatter):
    def __init__(self) -> None:
        self._renderer = LocaleAwareDecimalRenderer(locale="de-DE")

    def format_header(self, data: AddToBasketResponse) -> str:
        return "=== Current Basket ==="

    def format_body(self, data: AddToBasketResponse) -> str:
        return "\n".join(data.receipt_lines)

    def format_footer(self, data: AddToBasketResponse) -> str:
        return "\n".join([
            "-" * 22,
            (
                f"Total:  {self._renderer.render(data.total_price)}"
                f"  ({data.item_count} items)"
            ),
        ])


class ReceiptFormatter(AbstractTemplateFormatter):
    def __init__(self) -> None:
        self._renderer = LocaleAwareDecimalRenderer(locale="de-DE")

    def format_header(self, data: CheckoutResponse) -> str:
        return "=== ALDI ShopFast Receipt ==="

    def format_body(self, data: CheckoutResponse) -> str:
        lines = list(data.receipt_lines)
        lines.append("-" * 26)
        return "\n".join(lines)

    def format_footer(self, data: CheckoutResponse) -> str:
        return "\n".join([
            f"TOTAL:  {self._renderer.render(data.total_price)}",
            "Thank you for shopping at ALDI!",
        ])


class BasketPresenter:
    def __init__(self) -> None:
        self._registry = FormatterStrategyRegistry()
        self._registry.register("basket-summary", BasketSummaryFormatter())
        self._registry.register("receipt", ReceiptFormatter())

    def format_basket(self, response: AddToBasketResponse) -> str:
        return self._registry.resolve("basket-summary").format(response)

    def format_receipt(self, response: CheckoutResponse) -> str:
        return self._registry.resolve("receipt").format(response)
