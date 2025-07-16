# 🏗️ Core business logic

##---

## 📁 Part 3: `core/data_io.py` — SQLite Integration

##```python

import sqlite3
import os

class InventoryDB:
    def __init__(self, db_path = "data/warehouse.db"):
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.conn = sqlite3.connect(db_path)
        self.create_table()
        
    def create_table(self):
        cursor = self.conn.cursor()
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS inventory (
        item_id INTEGER PRIMARY KEY,
        name TEXT,
        quantity INTEGER,
        threshold INTEGER
        )''')
        self.conn.commit()
        
    def insert_item(self, item):
        self.conn.execute(
            "INSERT OR REPLACE INTO inventory (item_id, name, quantity, threshold) VALUES (?, ?, ?, ?)",
            (item.item_id, item.name, item.quantity, item.threshold)
        )
        self.conn.commit()
       
    def fetch_all(self):
        cursor = self.conn.execute("SELECT * FROM inventory")
        return cursor.fetchall()
        
    def close(self):
        self.conn.close()
        
        