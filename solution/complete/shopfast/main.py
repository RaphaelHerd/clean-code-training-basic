"""
main — the assembly layer.

The only file permitted to import from all four layers simultaneously.
Responsible for instantiating concrete implementations and wiring them
together via dependency injection. No business logic lives here.

Run from this directory:
    python main.py
"""

from gateways.basket_presenter import BasketPresenter
from gateways.shopfast_facade import ShopFastFacade
from infrastructure.email_receipt_observer import EmailReceiptObserver
from infrastructure.in_memory_product_repository import InMemoryProductRepository
from infrastructure.logging_basket_repository import LoggingBasketRepository
from infrastructure.loyalty_points_observer import LoyaltyPointsObserver
from infrastructure.singleton_basket_repository import SingletonBasketRepository
from infrastructure.stock_management_observer import StockManagementObserver
from services.checkout_service import CheckoutService
from services.product_service import ProductService
from use_cases.add_to_basket_use_case import AddToBasketUseCase
from use_cases.checkout_use_case import CheckoutUseCase
from use_cases.events import EventBus
from use_cases.pricing_breakdown_use_case import PricingBreakdownUseCase
from use_cases.pricing_service import PricingService
from use_cases.pricing_strategies import ALDIWeeklySpecialStrategy, StandardPricingStrategy
from use_cases.promotion_factory import PromotionFactory


def main() -> None:
    """Assemble and run a complete ShopFast shopping session."""

    # ── Infrastructure ────────────────────────────────────────────────────────
    # SingletonBasketRepository (CA-13-1): one shared in-memory store
    # LoggingBasketRepository   (CA-13-4): proxy that audits every repo call
    product_repo = InMemoryProductRepository()
    basket_repo = LoggingBasketRepository(SingletonBasketRepository())

    # ── Observer / Event Bus (CA-14) ──────────────────────────────────────────
    event_bus = EventBus()
    event_bus.subscribe(LoyaltyPointsObserver())
    event_bus.subscribe(StockManagementObserver())
    event_bus.subscribe(EmailReceiptObserver())

    # ── Pricing (CA-15 Strategy + CA-10 DI) ──────────────────────────────────
    # Swap StandardPricingStrategy → ALDIWeeklySpecialStrategy to change pricing
    pricing_service = PricingService(StandardPricingStrategy())
    promotion_factory = PromotionFactory()

    # ── Use Cases (CA-03, CA-04, CA-10, CA-13, CA-14) ────────────────────────
    add_use_case = AddToBasketUseCase(basket_repo, product_repo)
    pricing_breakdown_use_case = PricingBreakdownUseCase(
        basket_repo,
        pricing_service,
        promotion_factory,
    )
    checkout_use_case = CheckoutUseCase(
        basket_repo, pricing_service, promotion_factory, event_bus
    )

    # ── Services (CA-12 SOA) ──────────────────────────────────────────────────
    product_service = ProductService(product_repo)
    checkout_service = CheckoutService(
        add_use_case,
        checkout_use_case,
        pricing_breakdown_use_case,
    )

    # ── Gateways (CA-05, CA-13-3 Facade) ─────────────────────────────────────
    presenter = BasketPresenter()
    facade = ShopFastFacade(product_service, checkout_service, presenter)

    # ── Demo scenario ─────────────────────────────────────────────────────────
    print("=" * 52)
    print("  ALDI ShopFast -- complete demo")
    print("=" * 52)

    print("\n-- Available Products " + "-" * 31)
    for product in facade.list_products():
        print(f"  {product.id}  {product.name:<30}  EUR {product.unit_price}")

    print("\n-- Adding items " + "-" * 37)
    facade.add_item("basket-1", "P001", 2)   # 2x Whole Milk (Dairy - weekly special applies)
    facade.add_item("basket-1", "P002", 1)   # 1x Sourdough Bread (Bakery)
    facade.add_item("basket-1", "P004", 1)   # 1x Cheddar (Dairy)

    print("\n-- Checkout: Weekend Bundle (10% Off + Free Delivery) " + "-" * 0)
    facade.checkout("basket-1", promotion_code="WEEKEND")

    print("\n-- IoC demo: swap to ALDIWeeklySpecialStrategy " + "-" * 5)
    weekly_pricing = PricingService(ALDIWeeklySpecialStrategy())
    weekly_breakdown_uc = PricingBreakdownUseCase(
        basket_repo,
        weekly_pricing,
        promotion_factory,
    )
    weekly_checkout_uc = CheckoutUseCase(
        basket_repo, weekly_pricing, promotion_factory, EventBus()
    )
    weekly_checkout_svc = CheckoutService(
        add_use_case,
        weekly_checkout_uc,
        weekly_breakdown_uc,
    )
    weekly_facade = ShopFastFacade(product_service, weekly_checkout_svc, presenter)

    SingletonBasketRepository.reset()
    basket_repo_fresh = LoggingBasketRepository(SingletonBasketRepository())
    add_uc_fresh = AddToBasketUseCase(basket_repo_fresh, product_repo)
    weekly_breakdown_uc2 = PricingBreakdownUseCase(
        basket_repo_fresh,
        weekly_pricing,
        promotion_factory,
    )
    weekly_checkout_uc2 = CheckoutUseCase(
        basket_repo_fresh, weekly_pricing, promotion_factory, EventBus()
    )
    weekly_svc2 = CheckoutService(
        add_uc_fresh,
        weekly_checkout_uc2,
        weekly_breakdown_uc2,
    )
    weekly_facade2 = ShopFastFacade(product_service, weekly_svc2, presenter)

    weekly_facade2.add_item("basket-2", "P001", 2)
    weekly_facade2.add_item("basket-2", "P002", 1)
    weekly_facade2.add_item("basket-2", "P004", 1)

    print("\n-- Checkout: Weekly Special pricing, no promotion code " + "-" * 0)
    weekly_facade2.checkout("basket-2")


if __name__ == "__main__":
    main()
