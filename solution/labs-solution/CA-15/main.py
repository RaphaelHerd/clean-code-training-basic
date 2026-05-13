"""main — the assembly layer."""
from infrastructure.in_memory_product_repository import InMemoryProductRepository
from infrastructure.csv_basket_repository import CsvBasketRepository
from infrastructure.loyalty_points_observer import LoyaltyPointsObserver
from infrastructure.stock_management_observer import StockManagementObserver
from infrastructure.email_receipt_observer import EmailReceiptObserver
from use_cases.add_to_basket_use_case import AddToBasketUseCase
from use_cases.checkout_use_case import CheckoutUseCase
from use_cases.pricing_breakdown_use_case import PricingBreakdownUseCase
from use_cases.pricing_service import PricingService
from use_cases.pricing_strategies import StandardPricingStrategy, ALDIWeeklySpecialStrategy
from use_cases.promotion_factory import PromotionFactory
from use_cases.events import EventBus
from services.product_service import ProductService
from services.checkout_service import CheckoutService
from gateways.basket_presenter import BasketPresenter
from gateways.basket_controller import BasketController
from gateways.pricing_presenter import PricingPresenter


def main() -> None:
    product_repo = InMemoryProductRepository()
    basket_repo = CsvBasketRepository(data_dir="data")

    # Swap strategy here — nothing else changes:
    pricing_service = PricingService(StandardPricingStrategy())
    # pricing_service = PricingService(ALDIWeeklySpecialStrategy())

    promotion_factory = PromotionFactory()

    event_bus = EventBus()
    event_bus.subscribe(LoyaltyPointsObserver())
    event_bus.subscribe(StockManagementObserver())
    event_bus.subscribe(EmailReceiptObserver())

    add_use_case = AddToBasketUseCase(basket_repo, product_repo)
    checkout_use_case = CheckoutUseCase(basket_repo, pricing_service, promotion_factory, event_bus)
    pricing_breakdown_use_case = PricingBreakdownUseCase(
        basket_repo,
        pricing_service,
        promotion_factory,
    )

    product_service = ProductService(product_repo)
    checkout_service = CheckoutService(
        add_use_case,
        checkout_use_case,
        pricing_breakdown_use_case,
    )

    presenter = BasketPresenter()
    pricing_presenter = PricingPresenter()
    controller = BasketController(checkout_service, presenter, pricing_presenter)

    print("── Adding items ──────────────────────")
    controller.add_item("basket-1", "P001", 2)   # Dairy — discounted with WeeklySpecial
    controller.add_item("basket-1", "P002", 1)   # Bakery — discounted with WeeklySpecial
    controller.add_item("basket-1", "P003", 1)   # Beverages — not discounted

    print("\n── Checkout ──────────────────────────")
    controller.checkout("basket-1")


if __name__ == "__main__":
    main()
