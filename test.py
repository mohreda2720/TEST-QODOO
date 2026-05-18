class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, name: str, price: float, quantity: int = 1):
        if price < 0:
            raise ValueError("Price cannot be negative")
        if quantity <= 0:
            raise ValueError("Quantity must be at least 1")
        
        # Check if item already exists, if so, update quantity
        for item in self.items:
            if item['name'] == name:
                item['quantity'] += quantity
                return
        
        self.items.append({"name": name, "price": price, "quantity": quantity})

    def calculate_subtotal(self) -> float:
        return sum(item['price'] * item['quantity'] for item in self.items)

    def apply_discount(self, subtotal: float, discount_code: str) -> float:
        if discount_code == "SAVE10":
            return subtotal * 0.90
        elif discount_code == "SAVE20":
            return subtotal * 0.80
        return subtotal

    def get_total(self, discount_code: str = None, tax_rate: float = 0.05) -> float:
        subtotal = self.calculate_subtotal()
        if discount_code:
            subtotal = self.apply_discount(subtotal, discount_code)
        
        total = subtotal * (1 + tax_rate)
        return round(total, 2)