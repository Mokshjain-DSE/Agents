class Warehouse:
    def __init__(self):
        self.inventory = {}
        
    def add_item(self, item):
        self.inventory[item.item_id] = item
       
    def remove_item(self, item_id):
        if item_id in self.inventory:
            del self.inventory[item_id]
            
    def view_inventory(self):
        print("Current Inventory: ")
        for item in self.inventory.values():
            print(item)