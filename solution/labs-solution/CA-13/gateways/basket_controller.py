from use_cases.service_interfaces import ICheckoutService
from use_cases.dto import AddToBasketRequest, CheckoutRequest
from gateways.basket_presenter import BasketPresenter


class BasketController:

    def __init__(
        self,
        checkout_service: ICheckoutService,
        presenter: BasketPresenter,
    ) -> None:
        self._service = checkout_service
        self._presenter = presenter

    def add_item(self, basket_id: str, product_id: str, quantity: int) -> None:
        request = AddToBasketRequest(basket_id=basket_id, product_id=product_id, quantity=quantity)
        response = self._service.add_to_basket(request)
        print(self._presenter.format_basket(response))

    def checkout(self, basket_id: str, promotion_code: str = "") -> None:
        request = CheckoutRequest(basket_id=basket_id, promotion_code=promotion_code)
        response = self._service.checkout(request)
        print(self._presenter.format_receipt(response))
