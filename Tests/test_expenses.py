import unittest
from datetime import date
from decimal import Decimal

from app import create_app
from init_extension import db
from models import ExpenseTrans

class TestExpenses(unittest.TestCase):
    ### Runs before every test.
    def setUp(self):
        self.app = create_app({
            "TESTING": True,
            "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:" # Test in-memory database using SQLite
        })

        ### Creates a test client that mocks a HTTP request.
        self.context = self.app.app_context()
        self.context.push()
        self.client = self.app.test_client()

        ### Mock expense data:
        self.expenses = [
            {
                "date": date(2026, 11, 5),
                "expense": "Coffee",
                "category": "Food", ### Placeholder until confirmed categories are set.
                "amount": Decimal("8.50")
            },

            {
                "date": date(2026, 11, 7),
                "expense": "Gas",
                "category": "Transport",
                "amount": Decimal("25.00")
            },

            {
                "date": date(2026, 11, 8),
                "expense": "Groceries",
                "category": "Food",
                "amount": Decimal("125.60")
            },

            {
                "date": date(2026, 11, 9),
                "expense": "Internet",
                "category": "Utilities",
                "amount": Decimal("70.51")
            },

            {
                "date": date(2026, 11, 11),
                "expense": "Lunch",
                "category": "Food",
                "amount": Decimal("15.00")
            },

            {
                "date": date(2026, 11, 4),
                "expense": "Car Repair",
                "category": "Transport",
                "amount": Decimal("200.00")
            },

            {
                "date": date(2026, 10, 30),
                "expense": "Rent",
                "category": "Housing",
                "amount": Decimal("2500.00")
            }
        ]

    ### Runs after every test.
    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.context.pop()

    def test_calculation_returnsTotalExpenses(self):
        total_expenses = sum(expense["amount"] for expense in self.expenses)

        self.assertEqual(total_expenses, Decimal("2944.61"))

    def test_calculation_returnsTotalTransactions(self):
        total_transactions = len(self.expenses)

        self.assertEqual(total_transactions, 7)

    def test_calculation_returnsLargestExpense(self):
        largest_expense = max(
            (expense["amount"] for expense in self.expenses),
            default=0
        )

        self.assertEqual(largest_expense, Decimal("2500.00"))

if __name__ == "__main__":
    unittest.main()