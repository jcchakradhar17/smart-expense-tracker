"""
Unit tests for service layer.
"""

import os
import tempfile
import unittest
from pathlib import Path

from expense_tracker.services import ExpenseService
from expense_tracker.database import ExpenseDatabase
from expense_tracker.config import config


class TestExpenseService(unittest.TestCase):
    """Test cases for ExpenseService."""
    
    def setUp(self):
        """Set up test fixtures."""
        # Create temporary database for testing
        temp_file = tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json')
        temp_file.close()
        self.db_path = Path(temp_file.name)
        database = ExpenseDatabase(db_path=self.db_path)
        self.service = ExpenseService(database=database)
    
    def tearDown(self):
        """Clean up test fixtures."""
        if self.db_path.exists():
            self.db_path.unlink()
    
    def test_add_expense(self):
        """Test adding expense through service."""
        expense = self.service.add_expense(
            date="2024-01-15",
            amount="25.50",
            category="food",
            description="Lunch"
        )
        
        self.assertIsNotNone(expense)
        self.assertEqual(expense.amount, 25.50)
        self.assertEqual(expense.category, "food")
    
    def test_add_expense_invalid_amount(self):
        """Test adding expense with invalid amount."""
        with self.assertRaises(ValueError):
            self.service.add_expense(
                date="2024-01-15",
                amount="invalid",
                category="food"
            )
    
    def test_add_expense_invalid_category(self):
        """Test adding expense with invalid category."""
        with self.assertRaises(ValueError):
            self.service.add_expense(
                date="2024-01-15",
                amount="25.50",
                category="invalid_category"
            )
    
    def test_update_expense(self):
        """Test updating expense through service."""
        expense = self.service.add_expense(
            date="2024-01-15",
            amount="25.50",
            category="food"
        )
        
        success = self.service.update_expense(
            expense.id,
            amount="30.00"
        )
        
        self.assertTrue(success)
        updated = self.service.get_expense(expense.id)
        self.assertEqual(updated.amount, 30.00)
    
    def test_delete_expense(self):
        """Test deleting expense through service."""
        expense = self.service.add_expense(
            date="2024-01-15",
            amount="25.50",
            category="food"
        )
        
        success = self.service.delete_expense(expense.id)
        
        self.assertTrue(success)
        deleted = self.service.get_expense(expense.id)
        self.assertIsNone(deleted)
    
    def test_get_monthly_summary(self):
        """Test generating monthly summary."""
        self.service.add_expense(date="2024-01-15", amount="25.50", category="food")
        self.service.add_expense(date="2024-01-20", amount="50.00", category="bills")
        self.service.add_expense(date="2024-01-25", amount="30.00", category="food")
        self.service.add_expense(date="2024-02-10", amount="40.00", category="travel")
        
        summary = self.service.get_monthly_summary(2024, 1)
        
        self.assertEqual(summary['total'], 105.50)
        self.assertEqual(summary['food'], 55.50)
        self.assertEqual(summary['bills'], 50.00)
    
    def test_get_category_summary(self):
        """Test generating category summary."""
        self.service.add_expense(date="2024-01-15", amount="25.50", category="food")
        self.service.add_expense(date="2024-01-20", amount="50.00", category="bills")
        self.service.add_expense(date="2024-01-25", amount="30.00", category="food")
        
        summary = self.service.get_category_summary()
        
        self.assertEqual(summary['food'], 55.50)
        self.assertEqual(summary['bills'], 50.00)
    
    def test_export_to_csv(self):
        """Test exporting expenses to CSV."""
        self.service.add_expense(date="2024-01-15", amount="25.50", category="food")
        self.service.add_expense(date="2024-01-20", amount="50.00", category="bills")
        
        # Use temporary directory for export
        temp_export_dir = tempfile.mkdtemp()
        original_export_dir = config.export_dir
        config.export_dir = Path(temp_export_dir)
        
        try:
            filepath = self.service.export_to_csv(filename="test_export.csv")
            
            self.assertTrue(filepath.exists())
            self.assertTrue(filepath.suffix == '.csv')
        finally:
            # Restore original export dir and clean up
            config.export_dir = original_export_dir
            import shutil
            shutil.rmtree(temp_export_dir, ignore_errors=True)
    
    def test_get_statistics(self):
        """Test getting overall statistics."""
        self.service.add_expense(date="2024-01-15", amount="25.50", category="food")
        self.service.add_expense(date="2024-01-20", amount="50.00", category="bills")
        self.service.add_expense(date="2024-01-25", amount="30.00", category="food")
        
        stats = self.service.get_statistics()
        
        self.assertEqual(stats['total_expenses'], 3)
        self.assertEqual(stats['total_amount'], 105.50)
        self.assertEqual(stats['average_amount'], 105.50 / 3)
        self.assertEqual(stats['categories_used'], 2)
        self.assertEqual(stats['category_count']['food'], 2)
        self.assertEqual(stats['category_count']['bills'], 1)


if __name__ == '__main__':
    unittest.main()
