# 🔁 CLI entry point / simulation engine
from core.product import WarehouseItem
from core.warehouse import Warehouse
from agents.inventory_agent import InventoryAgent
from agents.smart_restock_agent import SmartRestockAgent
from agents.finance_agent import FinanceAgent
from agents.logistics_agent import LogisticsAgent
from models.demand_predictor import DemandPredictor
from core.data_io import InventoryDB

import pandas as pd

def simulate_sales(item_id):
    return pd.DataFrame({
    "week": list(range(1,11)),
    "demand": [3,5,4,6,5,7,8,9,10,11]
    })
    
def show_menu():
    print("\n==== Warehouse Menu ====")
    print("1. View Inventory")
    print("2. Add Item")
    print("3. Remove Item")
    print("4. Check Low Stock")
    print("5. Smart Restock Suggestion")
    print("6. Approve + Fulfill Restock")
    print("7. Export to DB")
    print("8. View DB Contents")
    print("9. Exit")
    
def main():
    warehouse = Warehouse()
    finance = FinanceAgent(total_budget = 100000)
    logistics = LogisticsAgent()
    db = InventoryDB()
    
    item = WarehouseItem(101, "LED TV", 3, threshold = 5, price = 1500)
    warehouse.add_item(item)
    sales_df = simulate_sales(101)
    restock_agent = SmartRestockAgent(warehouse, sales_df)
    inventory_agent = InventoryAgent(warehouse)
    
    while True:
        show_menu()
        choice = input("Select Option:")
        
        if choice == '1':
            warehouse.view_inventory()
            
        elif choice == '2':
           iid = int(input("Item ID: "))
           name = input("Name: ")
           qty = int(input("Qty: "))
           thres = int(input("Threshold: "))
           price = int(input("Price: "))
           item = WarehouseItem(iid, name, qty, thres, price)
           warehouse.add_item(item)
           print(f"Added {name} to warehouse.")
           
        elif choice == '3':
            iid = int(input("Item ID to remove:"))
            warehouse.remove_item(iid)
            
        elif choice == '4':
            alerts = inventory_agent.monitor()
            for alert in alerts:
                print(alert)
              
        elif choice == '5':
            print("\n Smart Restock Suggestions (Threshold < 10): ")
            for pid, details in inventory_agent.inventory.items():
                if inventory_agent.should_restock(pid, threshold=10):
                    print(f"{details['name']} (Qty:{details['qty']}) → Consider restocking")
            
        elif choice == '6':
            pid = input("Enter Product ID to restock: ")
            pid = int(pid) if pid.isdigit() else pid
            
            if pid not in inventory_agent.inventory:
                print("Product not found in inventory.")
                continue
                
            item = inventory_agent.inventory[pid]
            predicted_demand = restock_agent.predictor.predict_next_week()
            required_qty = round(predicted_demand - item['qty'])
            
            if required_qty <= 0:
                print("No need to restock.")
                continue
                
            total_cost = required_qty * float(input(f"Enter cost per unit of {item['name']}: ₹"))
            item_name = item['name']
                
            if finance_agent.approve_purchase(total_cost, item_name):
                inventory_agent.add_stock(pid, item_name, required_qty, item['category'])
                print(f"Restocked {required_qty} units of {item_name}.")
            else:
                print("Finance denied restocking {item_name}.")
                           
        elif choice == '7':
            for item in warehouse.inventory.values():
                db.insert_item(item)
            print("Inventory exported to DB.")
           
        elif choice == '8':
            print("Inventory from DB:")
            for now in db.fetch_all():
                print(now)
               
        elif choice == '9':
            db.close()
            print("Exiting. Bye!")
            break
            
        else:
            print("Invalid option")
         
if __name__ ==  "__main__":
    main()