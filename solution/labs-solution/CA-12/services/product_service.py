from entities.product import Product
from use_cases.repositories import ProductRepository


class ProductService:

    def __init__(self, product_repository: ProductRepository) -> None:
        self._repo = product_repository

    def get_product(self, product_id: str) -> Product | None:
        return self._repo.find_by_id(product_id)

    def list_products(self) -> list[Product]:
        return self._repo.list_all()
