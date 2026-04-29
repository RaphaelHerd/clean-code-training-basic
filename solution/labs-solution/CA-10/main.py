"""main — the assembly layer."""
from infrastructure.in_memory_product_repository import InMemoryProductRepository
from infrastructure.in_memory_basket_repository import InMemoryBasketRepository
from use_cases.add_to_basket_use_case import AddToBasketUseCase
from use_cases.checkout_use_case import CheckoutUseCase
from use_cases.pricing_service import PricingService
# from use_cases.zero_pricing_service import ZeroPricingService  # swap to demonstrate IoC
from gateways.basket_presenter import BasketPresenter
from gateways.basket_controller import BasketController


def main() -> None:
    product_repo = InMemoryProductRepository()
    basket_repo = InMemoryBasketRepository()

    pricing_service = PricingService()
    # pricing_service = ZeroPricingService()  # swap this one line — nothing else changes

    add_use_case = AddToBasketUseCase(basket_repo, product_repo)
    checkout_use_case = CheckoutUseCase(basket_repo, pricing_service)

    presenter = BasketPresenter()
    controller = BasketController(add_use_case, checkout_use_case, presenter)

    print("── Adding items ──────────────────────")
    controller.add_item("basket-1", "P001", 2)
    controller.add_item("basket-1", "P002", 1)
    controller.add_item("basket-1", "P004", 1)

    print("\n── Checkout ──────────────────────────")
    controller.checkout("basket-1")


if __name__ == "__main__":
    main()
