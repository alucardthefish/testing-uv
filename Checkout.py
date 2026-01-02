

class Checkout:
    class Discount:
        def __init__(self, number_of_items, price):
            self.number_of_items = number_of_items
            self.price = price

    def __init__(self):
        self.prices = {}
        self.total = 0
        self.discounts = {}
        self.items = {}

    def add_item_price(self, item, price):
        self.prices[item] = price

    def add_item(self, item):
        if item not in self.prices:
            raise Exception(f"Item '{item}' not found in price list.")
        if item in self.items:
            self.items[item] += 1
        else:
            self.items[item] = 1

    def calculate_total(self):
        total = 0
        for item, quantity in self.items.items():
            total += self.calculate_item_total(item, quantity)
        return total

    def calculate_item_total(self, item, quantity):
        total = 0
        if item in self.discounts:
            discount = self.discounts[item]
            if quantity >= discount.number_of_items:
                total += self.calculate_item_discounted_total(item, quantity, discount)
            else:
                total += self.prices[item] * quantity
        else:
            total += self.prices[item] * quantity
        return total

    def calculate_item_discounted_total(self, item, quantity, discount):
        total = 0
        num_of_discounts = quantity / discount.number_of_items
        total += num_of_discounts * discount.price
        remaining = quantity % discount.number_of_items
        total += remaining * self.prices[item]
        return total

    def add_discount(self, item, number_of_items, price):
        discount = self.Discount(number_of_items, price)
        self.discounts[item] = discount