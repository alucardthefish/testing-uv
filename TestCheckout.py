import pytest
from Checkout import Checkout


@pytest.fixture
def checkout():
    checkout = Checkout()
    checkout.add_item_price("apple", 1.0)
    checkout.add_item_price("banana", 2.0)
    return checkout

def test_can_calculate_total(checkout):
    checkout.add_item("apple")
    assert checkout.calculate_total() == 1.0

def test_get_correct_total_with_multiple_items(checkout):
    checkout.add_item("apple")
    checkout.add_item("banana")
    assert checkout.calculate_total() == 3.0

def test_can_add_discount_rule(checkout):
    checkout.add_discount("apple", 2, 1.5)  # Buy 2 apples for $1.5

def test_can_apply_discount_rule(checkout):
    checkout.add_discount("apple", 3, 2)  # Buy 3 apples for $2
    checkout.add_item("apple")
    checkout.add_item("apple")
    checkout.add_item("apple")
    assert checkout.calculate_total() == 2

def test_exception_with_bad_item(checkout):
    with pytest.raises(Exception):
        checkout.add_item("carrot")
