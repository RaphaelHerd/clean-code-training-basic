from abc import ABC, abstractmethod
from decimal import Decimal


class Promotion(ABC):
    """Component: shared interface for all single and composite promotions."""

    @property
    @abstractmethod
    def description(self) -> str:
        """Human-readable label shown on the receipt."""
        ...

    @abstractmethod
    def apply(self, subtotal: Decimal) -> Decimal:
        """Return the discount amount (positive value) to subtract from subtotal."""
        ...


class PercentageOffPromotion(Promotion):
    """Leaf: applies a fixed percentage discount to the subtotal."""

    def __init__(self, rate: Decimal, label: str) -> None:
        self._rate = rate
        self._label = label

    @property
    def description(self) -> str:
        return self._label

    def apply(self, subtotal: Decimal) -> Decimal:
        return subtotal * self._rate


class BuyOneGetOneFreePromotion(Promotion):
    """Leaf: 50 % off the total (BOGO approximation for a mixed basket)."""

    @property
    def description(self) -> str:
        return "Buy One Get One Free"

    def apply(self, subtotal: Decimal) -> Decimal:
        return subtotal * Decimal("0.50")


class FreeDeliveryPromotion(Promotion):
    """Leaf: removes a fixed delivery charge of €2.99."""

    DELIVERY_CHARGE = Decimal("2.99")

    @property
    def description(self) -> str:
        return "Free Delivery"

    def apply(self, subtotal: Decimal) -> Decimal:
        return min(subtotal, self.DELIVERY_CHARGE)


class PromotionBundle(Promotion):
    """Composite: applies all contained promotions and sums their discounts.

    Each child receives the same original subtotal so discounts are additive,
    not chained. This is the standard behaviour for ALDI bundle promotions.
    """

    def __init__(self, promotions: list[Promotion], label: str) -> None:
        self._promotions = promotions
        self._label = label

    @property
    def description(self) -> str:
        return self._label

    def apply(self, subtotal: Decimal) -> Decimal:
        return sum(
            (p.apply(subtotal) for p in self._promotions),
            Decimal("0"),
        )
