"""Warenkorb (Shopping Cart) - im TDD-Modus entwickelt.

Feature 1: add_item
Feature 2: remove_item
Feature 3: get_total
Feature 4: Exception beim Entfernen eines nicht vorhandenen Artikels
"""


from dataclasses import dataclass


class ItemNotFoundError(Exception):
    """Wird ausgeloest, wenn ein Artikel entfernt werden soll, der
    nicht im Warenkorb liegt."""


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
        if name not in self._items:
            raise ItemNotFoundError(f"Artikel '{name}' ist nicht im Warenkorb.")
        del self._items[name]

    def get_total(self):
        return sum(item.price * item.quantity for item in self._items.values())

    def item_count(self):
        return len(self._items)
