from gateways.basket_presenter import BasketPresenter
from gateways.pricing_presenter import PricingPresenter
from use_cases.dto import AddToBasketRequest, CheckoutRequest, PricingBreakdownRequest
from use_cases.service_interfaces import ICheckoutService


class BasketController:
    """Translates raw CLI inputs into service requests and forwards responses to presenters."""

    def __init__(
        self,
        checkout_service: ICheckoutService,
        presenter: BasketPresenter,
        pricing_presenter: PricingPresenter,
    ) -> None:
        self._service = checkout_service
        self._presenter = presenter
        self._pricing_presenter = pricing_presenter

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

    def get_pricing_breakdown(self, basket_id: str, promotion_code: str = "") -> None:
        """Ask the checkout service for a pricing DTO and print the formatted summary."""
        request = PricingBreakdownRequest(
            basket_id=basket_id,
            promotion_code=promotion_code,
        )
        response = self._service.get_pricing_breakdown(request)
        print(self._pricing_presenter.format_summary(response))
