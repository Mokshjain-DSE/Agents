# 🤖 All intelligent agents
class FinanceAgent:
    def __init__(self, total_budget = 50000):
        self.budget = total_budget
        self.expenses = []
        self.transaction_log = []
        
    def approve_purchase(self, amount, item_name):
        if amount <= self.budget:
            self.budget -= amount
            self.expenses.append({'item': item_name, 'cost':amount})
            self.transaction_log.append(f"Approved {amount} for {item_name}")
            return True
        else:
            self.transaction_log.append(f"Rejected {amount} for {item_name} (insufficient funds)")
            return False
            
    def get_remaining_budget(self):
        return self.budget
        
    def show_expense_summary(self):
        print("\n Expense Summary: ")
        for e in self.expenses:
            print(f"\n Remaining Budget: {self.budget}")
            
    def show_logs(self):
        print("\n Finance Log: ")
        for log in self.transaction_log:
            print("•", log)
    