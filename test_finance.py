import unittest
from datetime import datetime, timedelta
from finance import Debtor, FinanceManager

class TestFinance(unittest.TestCase):
    def test_debtor_overdue(self):
        old_date = datetime.now() - timedelta(days=40)
        debtor = Debtor("John", 100, old_date)
        self.assertTrue(debtor.is_overdue())

    def test_profit(self):
        fm = FinanceManager()
        fm.add_revenue(200)
        fm.add_revenue(300)
        fm.add_expense(100)
        self.assertEqual(fm.profit(), 400)

if __name__ == "__main__":
    unittest.main()