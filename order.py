
class Order():
    def __init__(self):
        self.items = []
        self.price = 0.0

    def add_item(self, item: str) -> None:
        self.items.append(item)

    def __str__(self) -> str:
        return f'items: {self.items} price: ${self.price}'
    
    def __add__(self, other):
        new_order = Order()
        new_order.items = self.items + other.items
        new_order.price = self.price + other.price
        return new_order
