# pricing_module_v1.py — PROVIDED STARTER FILE (Lab CA-08)
#
# Copy this file into your use_cases/ directory.
# Follow Step 0 in task.md to wire it into the running application BEFORE refactoring.
#
# This module contains three intentional SOLID violations (SRP, OCP, ISP).
# The fourth violation (DIP) is introduced when you wire it into CheckoutUseCase
# in Step 0 — so you can see all four in context before fixing them.
#
# Read the violation markers in order: SRP → OCP → ISP → then look at CheckoutUseCase.

from abc import ABC, abstractmethod
from decimal import Decimal


# ── SRP Violation ─────────────────────────────────────────────────────────────
# PricingService has two reasons to change:
#   1. The pricing calculation rules change.
#   2. The way results are formatted and printed changes.
# Both responsibilities must be split into separate classes.
# Fix: move _print_summary and format_line_item to gateways/pricing_presenter.py

class PricingService:
    TAX_RATE = Decimal("0.19")

    def calculate_total(self, items, discount_code: str = "") -> Decimal:
        subtotal = sum(item.product.unit_price * item.quantity for item in items)

        # ── OCP Violation ──────────────────────────────────────────────────────
        # Adding a new discount type forces you to edit this method.
        # Fix: replace this chain with a DiscountPolicy ABC (see Step 2 in task.md).
        if discount_code == "PERCENT10":
            discount = subtotal * Decimal("0.10")
        elif discount_code == "PERCENT20":
            discount = subtotal * Decimal("0.20")
        elif discount_code == "STAFF":
            discount = subtotal * Decimal("0.15")
        else:
            discount = Decimal("0")

        after_discount = subtotal - discount
        tax = after_discount * self.TAX_RATE
        total = after_discount + tax

        # SRP violation: printing the summary belongs in a presenter, not here
        self._print_summary(subtotal, discount, tax, total)
        return total

    def _print_summary(self, subtotal, discount, tax, total) -> None:
        # SRP violation: this method belongs in gateways/pricing_presenter.py
        print(f"  Subtotal:  €{subtotal:.2f}")
        print(f"  Discount:  -€{discount:.2f}")
        print(f"  VAT:       €{tax:.2f}")
        print(f"  Total:     €{total:.2f}")

    def format_line_item(self, item) -> str:
        # SRP violation: formatting belongs in gateways/pricing_presenter.py
        price = item.product.unit_price * item.quantity
        return f"{item.product.name} x{item.quantity}  €{price:.2f}"


# ── ISP Violation ─────────────────────────────────────────────────────────────
# Every class that implements IBasketOperations must define all seven methods,
# even if it only needs two of them. generate_receipt and persist_basket
# don't belong at this layer at all.
# Fix: split into IBasketMutations and IBasketPricing (see Step 3 in task.md).

class IBasketOperations(ABC):
    @abstractmethod
    def add_item(self, basket, product, quantity): ...

    @abstractmethod
    def remove_item(self, basket, product_id): ...

    @abstractmethod
    def clear(self, basket): ...

    @abstractmethod
    def calculate_total(self, basket): ...

    @abstractmethod
    def apply_discount(self, basket, code): ...

    @abstractmethod
    def generate_receipt(self, basket): ...  # belongs in gateways/

    @abstractmethod
    def persist_basket(self, basket): ...    # belongs in infrastructure/
