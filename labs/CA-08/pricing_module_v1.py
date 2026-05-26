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
from entities.basket import BasketItem


# ── SRP Violation ─────────────────────────────────────────────────────────────
# This class mixes price calculation with debug output formatting.
# Fix: keep calculation in PricingService and move formatting to a presenter.

class PricingService:
    """Bad pricing implementation with SOLID violations.
    It deliberately mixes responsibilities and exposes helper methods
    that clients do not need.
    """
    
    TAX_RATE: Decimal = Decimal("0.19")

    def calculate_total(
        self, items: list[BasketItem], discount_code: str = ""
    ) -> Decimal:
        """Calculate a total, but also format debug output.
        SRP violation: calculation and presentation are coupled.
        """
        subtotal: Decimal = sum(
            (item.product.unit_price * item.quantity for item in items), Decimal("0")
        )

        # ── OCP Violation ──────────────────────────────────────────────────────
        # Each new discount code requires editing this chain.
        # Fix: replace the conditionals with DiscountPolicy objects.
        if discount_code == "PERCENT10":
            discount: Decimal = subtotal * Decimal("0.10")
        elif discount_code == "PERCENT20":
            discount = subtotal * Decimal("0.20")
        elif discount_code == "STAFF":
            discount = subtotal * Decimal("0.15")
        else:
            discount = Decimal("0")

        after_discount: Decimal = subtotal - discount
        tax: Decimal = self.apply_tax_rate(after_discount)  # ← ISP: forced to use interface method
        total: Decimal = after_discount + tax

        # ← SRP violation: calculation should not decide debug output format.
        self._log_pricing_breakdown(subtotal, discount, tax, total)

        return total

    def get_tax_rate(self) -> Decimal:
        """
        ISP violation: helper exposed through the public interface.
        """
        return self.TAX_RATE

    def apply_discount_percent(
        self, subtotal: Decimal, percent: Decimal
    ) -> Decimal:
        """
        ISP violation: helper exposed through the public interface.
        """
        return subtotal * percent

    def apply_tax_rate(self, amount: Decimal) -> Decimal:
        """
        ISP violation: helper exposed through the public interface.
        """
        return amount * self.get_tax_rate()

    def _log_pricing_breakdown(
        self, subtotal: Decimal, discount: Decimal, tax: Decimal, total: Decimal
    ) -> None:
        """
        SRP violation: formatting belongs outside the calculation service.
        """
        print(f"    [PRICING DEBUG] Subtotal: €{subtotal:.2f} | Discount: -€{discount:.2f} | Tax: €{tax:.2f} → Total: €{total:.2f}")


# ── ISP Violation ─────────────────────────────────────────────────────────────
# This interface forces clients and test doubles to know about internal helpers.
# Fix: expose only the operations the use case actually needs.

class IPricingService(ABC):
    """Bloated interface with calculation and helper methods.
    ISP violation: clients should not depend on methods they never call.
    """

    @abstractmethod
    def calculate_total(
        self, items: list[BasketItem], discount_code: str = ""
    ) -> Decimal:
        """Main operation used by CheckoutUseCase."""
        ...

    @abstractmethod
    def get_tax_rate(self) -> Decimal:
        """Internal helper forced onto every implementation."""
        ...

    @abstractmethod
    def apply_discount_percent(
        self, subtotal: Decimal, percent: Decimal
    ) -> Decimal:
        """Internal helper forced onto every implementation."""
        ...

    @abstractmethod
    def apply_tax_rate(self, amount: Decimal) -> Decimal:
        """Internal helper forced onto every implementation."""
        ...
