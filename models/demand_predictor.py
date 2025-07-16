# 🧠 ML/DL models

from sklearn.linear_model import LinearRegression

class DemandPredictor:
    def __init__(self, df):
        self.df = df
        self.model = LinearRegression()
        
    def train_model(self):
        X = self.df[['week']]
        y = self.df['demand']
        self.model.fit(X, y)
        
    def predict_next_week(self):
        next_week = [[self.df['week'].max() + 1]]
        return self.model.predict(next_week)[0]