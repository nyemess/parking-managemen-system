from datetime import datetime

class Debtor:
    def __init__(self, name, amount, date):
        self.name = name
        self.amount = amount
        self.date = date

    def is_overdue(self):
        return (datetime.now() - self.date).days > 30


class Creditor:
    def __init__(self, name, amount):
        self.name = name
        self.amount = amount


class FinanceManager:
    def __init__(self):
        self.revenue = []
        self.expenses = []
        self.debtors = []
        self.creditors = []
        self.passes_sold = []  # list of Pass objects

    def add_revenue(self, amount):
        self.revenue.append(amount)

    def add_expense(self, amount):
        self.expenses.append(amount)

    def total_revenue(self):
        return sum(self.revenue)

    def total_expenses(self):
        return sum(self.expenses)

    def profit(self):
        return self.total_revenue() - self.total_expenses()

    def add_debtor(self, debtor):
        self.debtors.append(debtor)

    def overdue_debtors(self):
        return [d for d in self.debtors if d.is_overdue()]

    def add_creditor(self, creditor):
        self.creditors.append(creditor)

    def get_creditors(self):
        return self.creditors

    def add_pass_sale(self, p):
        self.passes_sold.append(p)

    def pass_sales_by_type(self, month, year):
        result = {"weekly": 0, "monthly": 0, "single": 0}
        for p in self.passes_sold:
            if p.purchase_date.month == month and p.purchase_date.year == year:
                t = p.get_type()
                if t in result:
                    result[t] += p.price
        return result