"""Warenkorb (Shopping Cart) - im TDD-Modus entwickelt.

Feature 1: add_item
Feature 2: remove_item
Feature 3: get_total
Feature 4: Exception beim Entfernen eines nicht vorhandenen Artikels
"""


class Cart:
    def __init__(self):
        self._items = []

    def add_item(self, name, price, quantity):
        self._items.append((name, price, quantity))

    def item_count(self):
        return len(self._items)
