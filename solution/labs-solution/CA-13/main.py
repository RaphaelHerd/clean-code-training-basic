"""main — the assembly layer."""
from infrastructure.in_memory_product_repository import InMemoryProductRepository
from infrastructure.csv_basket_repository import CsvBasketRepository
from use_cases.add_to_basket_use_case import AddToBasketUseCase
from use_cases.checkout_use_case import CheckoutUseCase
from use_cases.pricing_breakdown_use_case import PricingBreakdownUseCase
from use_cases.pricing_service import PricingService
from use_cases.promotion_factory import PromotionFactory
from services.product_service import ProductService
from services.checkout_service import CheckoutService
from gateways.basket_presenter import BasketPresenter
from gateways.basket_controller import BasketController
from gateways.pricing_presenter import PricingPresenter


def main() -> None:
    product_repo = InMemoryProductRepository()
    basket_repo = CsvBasketRepository(data_dir="data")

    pricing_service = PricingService()
    promotion_factory = PromotionFactory()

    add_use_case = AddToBasketUseCase(basket_repo, product_repo)
    checkout_use_case = CheckoutUseCase(basket_repo, pricing_service, promotion_factory)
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
    controller.add_item("basket-1", "P001", 2)
    controller.add_item("basket-1", "P002", 1)
    controller.add_item("basket-1", "P004", 1)

    print("\n── Checkout (no promotion) ───────────")
    controller.checkout("basket-1")

    print("\n── Checkout (PERCENT10 promotion) ────")
    controller.add_item("basket-2", "P001", 2)
    controller.add_item("basket-2", "P004", 1)
    controller.checkout("basket-2", promotion_code="PERCENT10")


if __name__ == "__main__":
    main()
