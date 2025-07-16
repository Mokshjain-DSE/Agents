import sys
import os
sys.path.append(r"D:\Agentic_AI\Warehouse_AI_Systems") 

import streamlit as st
from agents.inventory_agent import InventoryAgent
from agents.finance_agent import FinanceAgent
from core.warehouse import Warehouse

warehouse = Warehouse()

inventory_agent = InventoryAgent(warehouse)
finance_agent = FinanceAgent(total_budget = 50000)

st.set_page_config(page_title = "📦 Warehouse Dashboard", layout = "centered" )

st.title("🏭 Warehouse AI System Dashboard")

st.subheader("📦 Inventory Status")
if inventory_agent.inventory:
    for pid, details in inventory_agent.inventory_items():
        low = "🔴 LOW" if details['qty'] < 10 else "🟢 OK"
        st.write(f"• {details['name']} - {details['qty']} units ({details['category']}) {low}")
        
else:
    st.info("No inventory items added yet.")
    
st.subheader("➕ Add New Item")
with st.form("add_item"):
    pid = st.text_input("Product ID")
    name = st.text_input("Name")
    category = st.selectbox("Category", ["Fruits", "Vegetables", "Electronics", "Others"])
    qty = st.number_input("Quantity", min_value = 1, step = 1)
    submitted = st.form_submit_button("Add to Inventory")
    
    if submitted:
        inventory_agent.add_stock(pid, name, qty, category)
        st.success(f"Added {qty} of {name}")
        
st.subheader("🔄 Restock Item with Finance Approval")
with st.form("restock_item"):
    pid = st.text_input("Restock Product_id")
    qty = st.number_input("Restock Quantity", min_value = 1, step = 1)
    cost = st.number_input("Cost per unit ,( ₹)", min_value = 1.0)
    restock  = st.form_submit_button("Request Restock")

    if restock:
        if pid in inventory_agent.inventory:
            total = qty * cost
            name = inventory_agent.inventory[pid]['name']
            cat = inventory_agent.inventory[pid]['category']
            approved = finance_agent.approve_purchase(total, name)
            if approved:
                inventory_agent.add_stock(pid, name, qty, cat)
                st.success(f"✅ Restocked {qty} of {name}")
            else:
                st.error("❌  Finance Agent denied the request")
        else:
            st.warning("Invalid Product ID ")
            
st.subheader("🧠 Agent Memory")
st.markdown("**Inventory Agent Log:**")
for log in inventory_agent.memory_log[-5:]:
    st.write("📌", log)
    
st.markdown("**Finance Agent Log:**")
for long in  finance_agent.transaction_log[-5:]:
    st.write("💸", log)