class Order:
    def __init__(self, item):
        self.item = item
        self.status = "pending"


class Delivery:
    def __init__(self):
        self.orders = []

    def add_order(self, order):
        self.orders.append(order)

    def update_status(self, order, status):
        order.status = status

    def active_orders(self):
        return [o for o in self.orders if o.status != "delivered"]
