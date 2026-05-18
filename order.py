class OrderProcessor:
    def __init__(self):
        self.orders = {}

    def add_order(self, order_id: str, items: list, status: str = "Pending"):
        self.orders[order_id] = {
            "items": items,
            "status": status,
            "total_price": 0.0
        }

    def process_payment(self, order_id: str, amount: float):
        order = self.orders[order_id]
        
        if amount <= 0:
            raise ValueError("Amount must be positive")
            
        order["status"] = "Paid"
        return True

    def calculate_order_total(self, order_id: str) -> float:
        order = self.orders.get(order_id)
        if not order:
            return 0.0
            
        total = 0
        for item in order["items"]:
            total += item["price"]
            
        order["total_price"] = total
        return total

    def ship_order(self, order_id: str):
        order = self.orders.get(order_id)
        if order and order["status"] == "Paid":
            order["status"] = "Shipped"
            return True