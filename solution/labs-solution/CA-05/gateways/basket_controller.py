from use_cases.add_to_basket_use_case import AddToBasketUseCase
from use_cases.checkout_use_case import CheckoutUseCase
from use_cases.dto import AddToBasketRequest, CheckoutRequest
from gateways.basket_presenter import BasketPresenter


class BasketController:

    def __init__(
        self,
        add_use_case: AddToBasketUseCase,
        checkout_use_case: CheckoutUseCase,
        presenter: BasketPresenter,
    ) -> None:
        self._add = add_use_case
        self._checkout = checkout_use_case
        self._presenter = presenter

    def add_item(self, basket_id: str, product_id: str, quantity: int) -> None:
        request = AddToBasketRequest(
            basket_id=basket_id,
            product_id=product_id,
            quantity=quantity,
        )
        response = self._add.execute(request)
        print(self._presenter.format_basket(response))

    def checkout(self, basket_id: str) -> None:
        request = CheckoutRequest(basket_id=basket_id)
        response = self._checkout.execute(request)
        print(self._presenter.format_receipt(response))
