from gateways.basket_presenter import BasketPresenter
from use_cases.dto import AddToBasketRequest, CheckoutRequest
from use_cases.service_interfaces import ICheckoutService


class BasketController:
    """Translates raw CLI inputs into service requests and forwards responses to the presenter."""

    def __init__(
        self,
        checkout_service: ICheckoutService,
        presenter: BasketPresenter,
    ) -> None:
        self._service = checkout_service
        self._presenter = presenter

    def add_item(self, basket_id: str, product_id: str, quantity: int) -> None:
        """Build an AddToBasketRequest, execute, and print the formatted basket."""
        request = AddToBasketRequest(
            basket_id=basket_id,
            product_id=product_id,
            quantity=quantity,
        )
        response = self._service.add_to_basket(request)
        print(self._presenter.format_basket(response))

    def checkout(self, basket_id: str, promotion_code: str = "") -> None:
        """Build a CheckoutRequest, execute, and print the formatted receipt."""
        request = CheckoutRequest(basket_id=basket_id, promotion_code=promotion_code)
        response = self._service.checkout(request)
        print(self._presenter.format_receipt(response))
