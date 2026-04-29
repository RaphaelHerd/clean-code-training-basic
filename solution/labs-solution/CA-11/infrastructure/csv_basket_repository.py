import csv
import os
from decimal import Decimal
from entities.product import Product
from entities.basket import Basket, BasketItem
from use_cases.repositories import BasketRepository


class CsvBasketRepository(BasketRepository):

    def __init__(self, data_dir: str = "data") -> None:
        self._dir = data_dir
        os.makedirs(self._dir, exist_ok=True)

    def _filepath(self, basket_id: str) -> str:
        return os.path.join(self._dir, f"basket_{basket_id}.csv")

    def save(self, basket: Basket) -> None:
        with open(self._filepath(basket.id), "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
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
        with open(path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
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
