import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from cart import Cart


def test_add_item_increases_item_count():
    cart = Cart()
    cart.add_item("Apfel", price=0.40, quantity=3)
    assert cart.item_count() == 1
