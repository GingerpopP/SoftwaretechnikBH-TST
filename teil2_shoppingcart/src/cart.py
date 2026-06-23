"""Warenkorb (Shopping Cart) - im TDD-Modus entwickelt.

Feature 1: add_item
Feature 2: remove_item
Feature 3: get_total
Feature 4: Exception beim Entfernen eines nicht vorhandenen Artikels
"""


from dataclasses import dataclass


@dataclass
class CartItem:
    name: str
    price: float
    quantity: int


class Cart:
    def __init__(self):
        self._items: list[CartItem] = []

    def add_item(self, name, price, quantity):
        self._items.append(CartItem(name, price, quantity))

    def remove_item(self, name):
        for item in self._items:
            if item.name == name:
                self._items.remove(item)
                return

    def item_count(self):
        return len(self._items)
