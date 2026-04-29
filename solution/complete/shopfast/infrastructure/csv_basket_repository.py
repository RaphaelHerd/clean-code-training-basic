import csv
import os
from decimal import Decimal

from entities.basket import Basket, BasketItem
from entities.product import Product
from use_cases.repositories import BasketRepository


class CsvBasketRepository(BasketRepository):
    """Persists each basket to a CSV file: basket_{id}.csv inside data_dir.

    The CSV preserves the price at time of purchase — not the live catalogue price.
    """

    def __init__(self, data_dir: str = "data") -> None:
        self._dir = data_dir
        os.makedirs(self._dir, exist_ok=True)

    def _filepath(self, basket_id: str) -> str:
        return os.path.join(self._dir, f"basket_{basket_id}.csv")

    def save(self, basket: Basket) -> None:
        with open(self._filepath(basket.id), "w", newline="", encoding="utf-8") as csv_file:
            writer = csv.writer(csv_file)
            writer.writerow(["product_id", "product_name", "unit_price", "category", "quantity"])
            for item in basket.items:
                writer.writerow([
                    item.product.id,
                    item.product.name,
                    str(item.product.unit_price),
                    item.product.category,
                    item.quantity,
                ])

    def find_by_id(self, basket_id: str) -> Basket | None:
        path = self._filepath(basket_id)
        if not os.path.exists(path):
            return None
        basket = Basket(id=basket_id)
        with open(path, newline="", encoding="utf-8") as csv_file:
            reader = csv.DictReader(csv_file)
            for row in reader:
                product = Product(
                    id=row["product_id"],
                    name=row["product_name"],
                    unit_price=Decimal(row["unit_price"]),
                    category=row["category"],
                )
                basket.items.append(BasketItem(product=product, quantity=int(row["quantity"])))
        return basket

    def delete(self, basket_id: str) -> None:
        path = self._filepath(basket_id)
        if os.path.exists(path):
            os.remove(path)
