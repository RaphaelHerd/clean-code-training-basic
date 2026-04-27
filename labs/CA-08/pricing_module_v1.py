# pricing_module_v1.py — PROVIDED STARTER FILE
#
# This module was added by the team after the initial ShopFast release.
# It contains four distinct SOLID violations.
# Your task in Lab C-02 is to identify and fix each one.

from abc import ABC, abstractmethod
from decimal import Decimal


# ── SRP Violation ─────────────────────────────────────────────────────────────
# PricingService has two reasons to change:
#   1. The pricing calculation rules change.
#   2. The way results are formatted and printed changes.
# Both responsibilities must be split into separate classes.

class PricingService:
    TAX_RATE = Decimal("0.19")

    def calculate_total(self, items, discount_code: str = "") -> Decimal:
        subtotal = sum(item.product.unit_price * item.quantity for item in items)

        # ── OCP Violation ────────────────────────────────────────────────
        # Adding a new discount type means editing this if/elif chain.
        # A new discount type must not require touching this method.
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

        # SRP violation: output formatting mixed into business logic
        self._print_summary(subtotal, discount, tax, total)
        return total

    def _print_summary(self, subtotal, discount, tax, total) -> None:
        # SRP violation: this belongs in a presenter, not a pricing service
        print(f"  Subtotal:  €{subtotal:.2f}")
        print(f"  Discount:  -€{discount:.2f}")
        print(f"  VAT:       €{tax:.2f}")
        print(f"  Total:     €{total:.2f}")

    def format_line_item(self, item) -> str:
        # SRP violation: formatting belongs in the gateway layer
        price = item.product.unit_price * item.quantity
        return f"{item.product.name} x{item.quantity}  €{price:.2f}"


# ── ISP Violation ─────────────────────────────────────────────────────────────
# Every class that implements IBasketOperations must define all eight methods,
# even if it only needs two of them. Split this into smaller, focused interfaces.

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


# ── DIP Violation ─────────────────────────────────────────────────────────────
# CheckoutUseCase creates a concrete PricingService internally.
# It should depend on an abstraction (a Protocol or ABC), not on this class.
# Swapping the pricing implementation requires editing CheckoutUseCase.

class CheckoutUseCaseV1:
    def __init__(self, basket_repository):
        self._basket_repo = basket_repository
        self._pricing = PricingService()   # ← hard-coded concrete dependency

    def execute(self, basket_id: str) -> Decimal:
        basket = self._basket_repo.find_by_id(basket_id)
        if basket is None or not basket.items:
            raise ValueError("Basket is empty or not found")
        return self._pricing.calculate_total(basket.items)
