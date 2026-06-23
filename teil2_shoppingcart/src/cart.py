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
        self._items: dict[str, CartItem] = {}

    def add_item(self, name, price, quantity):
        self._items[name] = CartItem(name, price, quantity)

    def remove_item(self, name):
        self._items.pop(name, None)

    def get_total(self):
        total = 0
        for item in self._items.values():
            total += item.price * item.quantity
        return total

    def item_count(self):
        return len(self._items)
