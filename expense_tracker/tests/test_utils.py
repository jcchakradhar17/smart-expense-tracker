"""
Unit tests for utility functions.
"""

import unittest
from datetime import datetime

from expense_tracker.utils import (
    format_date,
    validate_amount,
    validate_category,
    format_currency
)
from expense_tracker.config import config


class TestUtils(unittest.TestCase):
    """Test cases for utility functions."""
    
    def test_format_date_with_date(self):
        """Test formatting date string."""
        date_str = "2024-01-15"
        formatted = format_date(date_str)
        
        self.assertEqual(formatted, "2024-01-15")
    
    def test_format_date_without_date(self):
        """Test formatting date when None is provided (should return today)."""
        formatted = format_date()
        
        # Should be valid date format
        datetime.strptime(formatted, "%Y-%m-%d")
    
    def test_format_date_invalid_format(self):
        """Test formatting invalid date format."""
        with self.assertRaises(ValueError):
            format_date("2024/01/15")
    
    def test_validate_amount_valid(self):
        """Test validating valid amount."""
        amount = validate_amount("25.50")
        
        self.assertEqual(amount, 25.50)
    
    def test_validate_amount_negative(self):
        """Test validating negative amount."""
        with self.assertRaises(ValueError):
            validate_amount("-10.00")
    
    def test_validate_amount_invalid(self):
        """Test validating invalid amount."""
        with self.assertRaises(ValueError):
            validate_amount("invalid")
    
    def test_validate_category_valid(self):
        """Test validating valid category."""
        category = validate_category("food", config.categories)
        
        self.assertEqual(category, "food")
    
    def test_validate_category_case_insensitive(self):
        """Test that category validation is case insensitive."""
        category = validate_category("FOOD", config.categories)
        
        self.assertEqual(category, "food")
    
    def test_validate_category_invalid(self):
        """Test validating invalid category."""
        with self.assertRaises(ValueError):
            validate_category("invalid_category", config.categories)
    
    def test_format_currency(self):
        """Test formatting amount as currency."""
        formatted = format_currency(25.50)
        
        self.assertEqual(formatted, "$25.50")
        
        formatted = format_currency(1000.5)
        self.assertEqual(formatted, "$1000.50")


if __name__ == '__main__':
    unittest.main()
