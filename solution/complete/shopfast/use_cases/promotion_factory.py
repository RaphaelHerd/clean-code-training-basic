from decimal import Decimal

from entities.promotions import (
    BuyOneGetOneFreePromotion,
    FreeDeliveryPromotion,
    PercentageOffPromotion,
    Promotion,
    PromotionBundle,
)


class PromotionFactory:
    """Abstract Factory: maps promotion codes to fully constructed Promotion objects.

    Adding a new promotion requires only a new entry here — CheckoutUseCase is untouched.
    """

    def create(self, code: str) -> Promotion:
        """Return a Promotion (leaf or composite) for the given code."""
        promotions: dict[str, Promotion] = {
            # Leaf promotions
            "PERCENT10":   PercentageOffPromotion(Decimal("0.10"), "10% Off"),
            "PERCENT20":   PercentageOffPromotion(Decimal("0.20"), "20% Off"),
            "BOGO":        BuyOneGetOneFreePromotion(),
            "FREEDEL":     FreeDeliveryPromotion(),
            # Composite bundle promotions (CA-13-2)
            "WEEKEND": PromotionBundle(
                promotions=[
                    PercentageOffPromotion(Decimal("0.10"), "10% Off"),
                    FreeDeliveryPromotion(),
                ],
                label="Weekend Special (10% Off + Free Delivery)",
            ),
            "STAFFWEEKLY": PromotionBundle(
                promotions=[
                    PercentageOffPromotion(Decimal("0.20"), "20% Off"),
                    FreeDeliveryPromotion(),
                ],
                label="Staff Weekly Deal (20% Off + Free Delivery)",
            ),
        }
        if code not in promotions:
            raise ValueError(f"Unknown promotion code: '{code}'")
        return promotions[code]
