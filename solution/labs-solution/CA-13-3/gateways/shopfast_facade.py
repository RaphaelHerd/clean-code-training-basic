from entities.product import Product
from gateways.basket_presenter import BasketPresenter
from use_cases.dto import AddToBasketRequest, CheckoutRequest
from use_cases.service_interfaces import ICheckoutService, IProductService


class ShopFastFacade:
    """Facade: single entry point for the CLI, hiding all subsystem wiring.

    Replaces the need for callers to hold separate references to the controller,
    presenter, and product service.
    """

    def __init__(
        self,
        product_service: IProductService,
        checkout_service: ICheckoutService,
        presenter: BasketPresenter,
    ) -> None:
        self._products = product_service
        self._checkout = checkout_service
        self._presenter = presenter

    def list_products(self) -> list[Product]:
        """Return all available products from the catalogue."""
        return self._products.list_products()

    def add_item(self, basket_id: str, product_id: str, quantity: int) -> None:
        """Add an item to the basket and print the updated basket summary."""
        request = AddToBasketRequest(
            basket_id=basket_id,
            product_id=product_id,
            quantity=quantity,
        )
        response = self._checkout.add_to_basket(request)
        print(self._presenter.format_basket(response))

    def checkout(self, basket_id: str, promotion_code: str = "") -> None:
        """Check out the basket (with optional promotion) and print the receipt."""
        request = CheckoutRequest(
            basket_id=basket_id,
            promotion_code=promotion_code,
        )
        response = self._checkout.checkout(request)
        print(self._presenter.format_receipt(response))
