"""
Business logic layer for expense management.

Handles expense operations, reporting, and data export.
"""

import csv
import logging
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from .models import Expense
from .database import ExpenseDatabase
from .config import config
from .utils import format_date, validate_amount, validate_category, format_currency

logger = logging.getLogger(__name__)


class ExpenseService:
    """
    Service layer for expense operations.
    
    Provides high-level business logic for managing expenses,
    generating reports, and exporting data.
    """
    
    def __init__(self, database: Optional[ExpenseDatabase] = None):
        """
        Initialize expense service with database instance.
        
        Args:
            database: ExpenseDatabase instance. Creates new one if None.
        """
        self.db = database or ExpenseDatabase()
        self.categories = config.categories
    
    def add_expense(
        self,
        date: str,
        amount: str,
        category: str,
        description: Optional[str] = None
    ) -> Expense:
        """
        Add a new expense.
        
        Args:
            date: Date in YYYY-MM-DD format
            amount: Expense amount as string
            category: Expense category
            description: Optional description
            
        Returns:
            Created Expense object
            
        Raises:
            ValueError: If validation fails
        """
        formatted_date = format_date(date)
        validated_amount = validate_amount(amount)
        validated_category = validate_category(category, self.categories)
        
        expense = Expense(
            id=0,  # Will be assigned by database
            date=formatted_date,
            amount=validated_amount,
            category=validated_category,
            description=description.strip() if description else None
        )
        
        return self.db.add_expense(expense)
    
    def update_expense(
        self,
        expense_id: int,
        date: Optional[str] = None,
        amount: Optional[str] = None,
        category: Optional[str] = None,
        description: Optional[str] = None
    ) -> bool:
        """
        Update an existing expense.
        
        Args:
            expense_id: ID of expense to update
            date: New date (optional)
            amount: New amount (optional)
            category: New category (optional)
            description: New description (optional)
            
        Returns:
            True if updated, False if not found
            
        Raises:
            ValueError: If validation fails
        """
        expense = self.db.get_expense(expense_id)
        if not expense:
            return False
        
        # Update only provided fields
        if date is not None:
            expense.date = format_date(date)
        if amount is not None:
            expense.amount = validate_amount(amount)
        if category is not None:
            expense.category = validate_category(category, self.categories)
        if description is not None:
            expense.description = description.strip() if description.strip() else None
        
        return self.db.update_expense(expense_id, expense)
    
    def delete_expense(self, expense_id: int) -> bool:
        """
        Delete an expense.
        
        Args:
            expense_id: ID of expense to delete
            
        Returns:
            True if deleted, False if not found
        """
        return self.db.delete_expense(expense_id)
    
    def get_expense(self, expense_id: int) -> Optional[Expense]:
        """
        Get expense by ID.
        
        Args:
            expense_id: ID of expense
            
        Returns:
            Expense object or None
        """
        return self.db.get_expense(expense_id)
    
    def get_all_expenses(self) -> List[Expense]:
        """
        Get all expenses.
        
        Returns:
            List of all expenses
        """
        return self.db.get_all_expenses()
    
    def get_monthly_summary(self, year: int, month: int) -> Dict[str, float]:
        """
        Generate monthly expense summary.
        
        Args:
            year: Year (e.g., 2024)
            month: Month (1-12)
            
        Returns:
            Dictionary with total and category-wise totals
        """
        expenses = self.db.get_expenses_by_month(year, month)
        
        summary: Dict[str, float] = {
            'total': 0.0
        }
        
        for expense in expenses:
            summary['total'] += expense.amount
            category_total = summary.get(expense.category, 0.0)
            summary[expense.category] = category_total + expense.amount
        
        return summary
    
    def get_category_summary(self, category: Optional[str] = None) -> Dict[str, float]:
        """
        Generate category-wise expense summary.
        
        Args:
            category: Specific category to summarize. If None, summarizes all.
            
        Returns:
            Dictionary with category totals
        """
        if category:
            expenses = self.db.get_expenses_by_category(category)
            return {category: sum(exp.amount for exp in expenses)}
        
        expenses = self.db.get_all_expenses()
        summary: Dict[str, float] = {}
        
        for expense in expenses:
            category_total = summary.get(expense.category, 0.0)
            summary[expense.category] = category_total + expense.amount
        
        return summary
    
    def export_to_csv(
        self,
        filename: Optional[str] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None
    ) -> Path:
        """
        Export expenses to CSV file.
        
        Args:
            filename: Output filename. Auto-generates if None.
            start_date: Optional start date filter (YYYY-MM-DD)
            end_date: Optional end date filter (YYYY-MM-DD)
            
        Returns:
            Path to created CSV file
            
        Raises:
            IOError: If file writing fails
        """
        # Get expenses (filtered if date range provided)
        if start_date and end_date:
            expenses = self.db.get_expenses_by_date_range(start_date, end_date)
        else:
            expenses = self.db.get_all_expenses()
        
        # Generate filename if not provided
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"expenses_{timestamp}.csv"
        
        # Ensure .csv extension
        if not filename.endswith('.csv'):
            filename += '.csv'
        
        # Ensure export directory exists
        config._ensure_directories()
        try:
            config.export_dir.mkdir(parents=True, exist_ok=True)
        except (PermissionError, OSError):
            pass
        
        filepath = config.export_dir / filename
        
        # Write CSV file
        try:
            with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = ['id', 'date', 'amount', 'category', 'description', 'created_at']
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                writer.writeheader()
                for expense in expenses:
                    writer.writerow(expense.to_dict())
            
            logger.info(f"Exported {len(expenses)} expenses to {filepath}")
            return filepath
        except IOError as e:
            logger.error(f"Error exporting to CSV: {e}")
            raise
    
    def get_statistics(self) -> Dict[str, any]:
        """
        Get overall expense statistics.
        
        Returns:
            Dictionary with various statistics
        """
        expenses = self.db.get_all_expenses()
        
        if not expenses:
            return {
                'total_expenses': 0,
                'total_amount': 0.0,
                'average_amount': 0.0,
                'category_count': {}
            }
        
        total_amount = sum(exp.amount for exp in expenses)
        category_count: Dict[str, int] = {}
        
        for expense in expenses:
            category_count[expense.category] = category_count.get(expense.category, 0) + 1
        
        return {
            'total_expenses': len(expenses),
            'total_amount': total_amount,
            'average_amount': total_amount / len(expenses),
            'category_count': category_count,
            'categories_used': len(category_count)
        }
