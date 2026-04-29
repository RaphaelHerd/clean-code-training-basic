from abc import ABC, abstractmethod
from decimal import Decimal


class Promotion(ABC):

    @property
    @abstractmethod
    def description(self) -> str: ...

    @abstractmethod
    def apply(self, subtotal: Decimal) -> Decimal:
        """Return the discount amount (positive value to subtract from subtotal)."""
        ...


class PercentageOffPromotion(Promotion):
    def __init__(self, rate: Decimal, label: str) -> None:
        self._rate = rate
        self._label = label

    @property
    def description(self) -> str:
        return self._label

    def apply(self, subtotal: Decimal) -> Decimal:
        return subtotal * self._rate


class BuyOneGetOneFreePromotion(Promotion):
    """Gives 50% off the total (approximation of BOGO for a mixed basket)."""

    @property
    def description(self) -> str:
        return "Buy One Get One Free"

    def apply(self, subtotal: Decimal) -> Decimal:
        return subtotal * Decimal("0.50")


class FreeDeliveryPromotion(Promotion):
    """Removes a fixed delivery charge of €2.99."""

    DELIVERY_CHARGE = Decimal("2.99")

    @property
    def description(self) -> str:
        return "Free Delivery"

    def apply(self, subtotal: Decimal) -> Decimal:
        return min(subtotal, self.DELIVERY_CHARGE)
