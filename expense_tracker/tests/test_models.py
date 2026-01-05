"""
Unit tests for expense models.
"""

import unittest
from datetime import datetime

from expense_tracker.models import Expense


class TestExpense(unittest.TestCase):
    """Test cases for Expense model."""
    
    def test_expense_creation(self):
        """Test creating a valid expense."""
        expense = Expense(
            id=1,
            date="2024-01-15",
            amount=25.50,
            category="food",
            description="Lunch"
        )
        
        self.assertEqual(expense.id, 1)
        self.assertEqual(expense.date, "2024-01-15")
        self.assertEqual(expense.amount, 25.50)
        self.assertEqual(expense.category, "food")
        self.assertEqual(expense.description, "Lunch")
        self.assertIsNotNone(expense.created_at)
    
    def test_expense_without_description(self):
        """Test creating expense without description."""
        expense = Expense(
            id=2,
            date="2024-01-16",
            amount=100.00,
            category="bills"
        )
        
        self.assertIsNone(expense.description)
    
    def test_expense_amount_rounding(self):
        """Test that amount is rounded to 2 decimal places."""
        # Python's round() uses "round half to even", so 25.555 rounds to 25.55
        # Use 25.556 which will round to 25.56
        expense = Expense(
            id=3,
            date="2024-01-17",
            amount=25.556,
            category="shopping"
        )
        
        self.assertEqual(expense.amount, 25.56)
        
        # Test another case: 25.555 should round to 25.55 (round half to even)
        expense2 = Expense(
            id=4,
            date="2024-01-17",
            amount=25.555,
            category="shopping"
        )
        
        self.assertEqual(expense2.amount, 25.55)
    
    def test_expense_invalid_date(self):
        """Test that invalid date format raises ValueError."""
        with self.assertRaises(ValueError):
            Expense(
                id=4,
                date="2024/01/15",  # Invalid format
                amount=25.50,
                category="food"
            )
    
    def test_expense_to_dict(self):
        """Test converting expense to dictionary."""
        expense = Expense(
            id=5,
            date="2024-01-18",
            amount=50.00,
            category="travel",
            description="Taxi"
        )
        
        expense_dict = expense.to_dict()
        
        self.assertIsInstance(expense_dict, dict)
        self.assertEqual(expense_dict['id'], 5)
        self.assertEqual(expense_dict['date'], "2024-01-18")
        self.assertEqual(expense_dict['amount'], 50.00)
        self.assertEqual(expense_dict['category'], "travel")
        self.assertEqual(expense_dict['description'], "Taxi")
    
    def test_expense_from_dict(self):
        """Test creating expense from dictionary."""
        data = {
            'id': 6,
            'date': '2024-01-19',
            'amount': 75.25,
            'category': 'entertainment',
            'description': 'Movie',
            'created_at': '2024-01-19T10:00:00'
        }
        
        expense = Expense.from_dict(data)
        
        self.assertEqual(expense.id, 6)
        self.assertEqual(expense.date, "2024-01-19")
        self.assertEqual(expense.amount, 75.25)
        self.assertEqual(expense.category, "entertainment")
        self.assertEqual(expense.description, "Movie")
    
    def test_expense_string_representation(self):
        """Test string representation of expense."""
        expense = Expense(
            id=7,
            date="2024-01-20",
            amount=30.00,
            category="food",
            description="Dinner"
        )
        
        expense_str = str(expense)
        self.assertIn("2024-01-20", expense_str)
        self.assertIn("food", expense_str)
        self.assertIn("30.00", expense_str)
        self.assertIn("Dinner", expense_str)


if __name__ == '__main__':
    unittest.main()
