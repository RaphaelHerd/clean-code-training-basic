from decimal import Decimal
from entities.promotions import (
    Promotion, PercentageOffPromotion,
    BuyOneGetOneFreePromotion, FreeDeliveryPromotion,
)


class PromotionFactory:

    def create(self, code: str) -> Promotion:
        promotions: dict[str, Promotion] = {
            "PERCENT10": PercentageOffPromotion(Decimal("0.10"), "10% Off"),
            "PERCENT20": PercentageOffPromotion(Decimal("0.20"), "20% Off"),
            "BOGO":      BuyOneGetOneFreePromotion(),
            "FREEDEL":   FreeDeliveryPromotion(),
        }
        if code not in promotions:
            raise ValueError(f"Unknown promotion code: '{code}'")
        return promotions[code]
