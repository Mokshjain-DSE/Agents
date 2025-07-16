# 🤖 Reinforcement learning agents (Step 7)
import random

class RestockRLAgent:
    def __init__(self):
        self.q_table = {}
        self.action = ['restock', 'wait']
        self.alpha = 0.1 #learning rate
        self.gamma = 0.9 #Discount
        self.epsilon = 0.2 #Exploration
        
    def choose_action(self, state):
        if random.random() < self.epsilon:
            return random.choice(self.action)
        return max(self.actions,  key = lambda a: self.q_table.get((state, a), 0))
        
    def update(self, state, action, reward, next_state):
        old_q = self.q_table.get((state, action), 0)
        future_q = max(self.q_table.get((next_state, a), 0) for a in self.actions)
        self.q_table[(state, action)] = old_q + self.alpha * (reward + self.gamma * future_q - old_q)
        
    def simulate(self):
        pass