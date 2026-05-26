from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class PricingBreakdown:
    subtotal: Decimal
    discount: Decimal
    tax: Decimal
    total: Decimal
