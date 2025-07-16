from collections import deque

class InventoryAgent:
    def __init__(self, warehouse):
        self.warehouse = warehouse
        self.inventory = {}
        self.incoming_queue = deque()
        self.memory_log = []
        
    def add_stock(self, product_id, name, qty, category, threshold = 10):
        if product_id not in self.inventory:
            self.inventory[product_id] = {
                'name':name, 
                'qty':0, 
                'category': str,
                'threshold': threshold
            }
        self.inventory[product_id]['qty'] +=  qty
        self.incoming_queue.append(product_id)
        self.memory_log.append(f"Added {qty} of {name}")
        
    def issue_stock(self, product_id, qty):
        if product_id in self.inventory and self[product_id]['qty'] >= qty:
            self.inventory[product_id]['qty'] -= qty
            self.memory_log.append(f"Issued {qty} from {self.inventory[product_id]['name']}")
        else: 
            self.memory_log.append(f"Failed to issue {qty} from {product} - insufficient stock.")
    
    def should_restock(self, product_id, threshold = 10):
        return self.inventory[product_id]['qty'] < threshold
            
    def report_slow_items(self):
        return [pid for pid, p in self.inventory.items() if p['qty'] > 50]
        
    def show_log(self):
        print("\nAgent Memory Log: ")
        for entry in self.memory_log:
            print("🧠", entry)
    
    def monitor(self, default_threshold = 10):
        alerts = []
        for pid, item in self.inventory.items():
            threshold = item.get('threshold', default_threshold)
            if item['qty'] < threshold:
                alerts.append(f"Low stock: {item['name']} (Qty: {item}{['qty']})")
        return alerts or ["All items sufficiently stocked."]
