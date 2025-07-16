class WarehouseItem:
    def __init__(self, item_id, name, quantity, threshold = 5, price = 100):
        self.item_id = item_id
        self.name = name
        self. quantity = quantity
        self.threshold = threshold
        self.price = price
        
    def __str__(self):
        return f"[{self.item_id}] {self.name} - Qty: {self.quantity}, Threshold: {self.threshold}"