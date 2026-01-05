"""
Unit tests for database layer.
"""

import json
import tempfile
import unittest
from pathlib import Path

from expense_tracker.database import ExpenseDatabase
from expense_tracker.models import Expense


class TestExpenseDatabase(unittest.TestCase):
    """Test cases for ExpenseDatabase."""
    
    def setUp(self):
        """Set up test fixtures."""
        # Create temporary file for testing
        self.temp_file = tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json')
        self.temp_file.close()
        self.db_path = Path(self.temp_file.name)
        self.db = ExpenseDatabase(db_path=self.db_path)
    
    def tearDown(self):
        """Clean up test fixtures."""
        if self.db_path.exists():
            self.db_path.unlink()
    
    def test_add_expense(self):
        """Test adding an expense."""
        expense = Expense(
            id=0,
            date="2024-01-15",
            amount=25.50,
            category="food",
            description="Lunch"
        )
        
        added_expense = self.db.add_expense(expense)
        
        self.assertEqual(added_expense.id, 1)
        self.assertEqual(added_expense.amount, 25.50)
        self.assertTrue(self.db_path.exists())
    
    def test_get_expense(self):
        """Test retrieving an expense by ID."""
        expense = Expense(
            id=0,
            date="2024-01-15",
            amount=25.50,
            category="food"
        )
        
        added_expense = self.db.add_expense(expense)
        retrieved = self.db.get_expense(added_expense.id)
        
        self.assertIsNotNone(retrieved)
        self.assertEqual(retrieved.id, added_expense.id)
        self.assertEqual(retrieved.amount, 25.50)
    
    def test_get_all_expenses(self):
        """Test retrieving all expenses."""
        expense1 = Expense(id=0, date="2024-01-15", amount=25.50, category="food")
        expense2 = Expense(id=0, date="2024-01-16", amount=50.00, category="bills")
        
        self.db.add_expense(expense1)
        self.db.add_expense(expense2)
        
        all_expenses = self.db.get_all_expenses()
        
        self.assertEqual(len(all_expenses), 2)
    
    def test_update_expense(self):
        """Test updating an expense."""
        expense = Expense(id=0, date="2024-01-15", amount=25.50, category="food")
        added_expense = self.db.add_expense(expense)
        
        updated_expense = Expense(
            id=added_expense.id,
            date="2024-01-15",
            amount=30.00,
            category="food"
        )
        
        success = self.db.update_expense(added_expense.id, updated_expense)
        
        self.assertTrue(success)
        retrieved = self.db.get_expense(added_expense.id)
        self.assertEqual(retrieved.amount, 30.00)
    
    def test_delete_expense(self):
        """Test deleting an expense."""
        expense = Expense(id=0, date="2024-01-15", amount=25.50, category="food")
        added_expense = self.db.add_expense(expense)
        
        success = self.db.delete_expense(added_expense.id)
        
        self.assertTrue(success)
        retrieved = self.db.get_expense(added_expense.id)
        self.assertIsNone(retrieved)
    
    def test_get_expenses_by_category(self):
        """Test filtering expenses by category."""
        expense1 = Expense(id=0, date="2024-01-15", amount=25.50, category="food")
        expense2 = Expense(id=0, date="2024-01-16", amount=50.00, category="bills")
        expense3 = Expense(id=0, date="2024-01-17", amount=30.00, category="food")
        
        self.db.add_expense(expense1)
        self.db.add_expense(expense2)
        self.db.add_expense(expense3)
        
        food_expenses = self.db.get_expenses_by_category("food")
        
        self.assertEqual(len(food_expenses), 2)
        self.assertTrue(all(exp.category == "food" for exp in food_expenses))
    
    def test_get_expenses_by_month(self):
        """Test filtering expenses by month."""
        expense1 = Expense(id=0, date="2024-01-15", amount=25.50, category="food")
        expense2 = Expense(id=0, date="2024-02-15", amount=50.00, category="bills")
        expense3 = Expense(id=0, date="2024-01-20", amount=30.00, category="food")
        
        self.db.add_expense(expense1)
        self.db.add_expense(expense2)
        self.db.add_expense(expense3)
        
        jan_expenses = self.db.get_expenses_by_month(2024, 1)
        
        self.assertEqual(len(jan_expenses), 2)
        self.assertTrue(all(exp.date.startswith("2024-01") for exp in jan_expenses))
    
    def test_persistence(self):
        """Test that expenses persist after database reload."""
        expense = Expense(id=0, date="2024-01-15", amount=25.50, category="food")
        added_expense = self.db.add_expense(expense)
        
        # Create new database instance with same path
        new_db = ExpenseDatabase(db_path=self.db_path)
        
        retrieved = new_db.get_expense(added_expense.id)
        
        self.assertIsNotNone(retrieved)
        self.assertEqual(retrieved.id, added_expense.id)
        self.assertEqual(retrieved.amount, 25.50)


if __name__ == '__main__':
    unittest.main()
