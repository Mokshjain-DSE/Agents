class LogisticsAgent:
    def __init__(self):
        self.shipments = []
        
    def fulfill_order(self, item_name, qty):
        self.shipments.append((item_name, qty))
        return f"Order placed for  {qty} x {item_name}"
        