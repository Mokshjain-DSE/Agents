from models.demand_predictor import DemandPredictor

class SmartRestockAgent:
    def __init__(self, warehouse, sales_df):
        self.warehouse = warehouse
        self.predictor = DemandPredictor(sales_df)
        self.predictor.train_model()
        
    def recommend(self, item_id):
        predicted = self.predictor.predict_next_week()
        current_qty = self.warehouse.inventory[item_id].quantity
        if current_qty < predicted:
            return f"Restock {item_id}: Need {predicted - current_qty} more units"
        return f"Stock sufficient for item {item_id}"   