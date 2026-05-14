from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class PricingBreakdown:
    """Calculated pricing parts before presentation formatting."""

    subtotal: Decimal
    discount: Decimal
    tax: Decimal
    total: Decimal
