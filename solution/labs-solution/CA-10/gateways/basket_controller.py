from gateways.basket_presenter import BasketPresenter
from gateways.pricing_presenter import PricingPresenter
from use_cases.add_to_basket_use_case import AddToBasketUseCase
from use_cases.checkout_use_case import CheckoutUseCase
from use_cases.dto import AddToBasketRequest, CheckoutRequest, PricingBreakdownRequest
from use_cases.pricing_breakdown_use_case import PricingBreakdownUseCase


class BasketController:

    def __init__(
        self,
        add_use_case: AddToBasketUseCase,
        checkout_use_case: CheckoutUseCase,
        pricing_breakdown_use_case: PricingBreakdownUseCase,
        presenter: BasketPresenter,
        pricing_presenter: PricingPresenter,
    ) -> None:
        self._add = add_use_case
        self._checkout = checkout_use_case
        self._pricing_breakdown = pricing_breakdown_use_case
        self._presenter = presenter
        self._pricing_presenter = pricing_presenter

    def add_item(self, basket_id: str, product_id: str, quantity: int) -> None:
        request = AddToBasketRequest(
            basket_id=basket_id,
            product_id=product_id,
            quantity=quantity,
        )
        response = self._add.execute(request)
        print(self._presenter.format_basket(response))

    def checkout(self, basket_id: str, discount_code: str = "") -> None:
        request = CheckoutRequest(
            basket_id=basket_id,
            discount_code=discount_code,
        )
        response = self._checkout.execute(request)
        print(self._presenter.format_receipt(response))

    def get_pricing_breakdown(self, basket_id: str, discount_code: str = "") -> None:
        request = PricingBreakdownRequest(
            basket_id=basket_id,
            discount_code=discount_code,
        )
        response = self._pricing_breakdown.execute(request)
        print(self._pricing_presenter.format_summary(response))
