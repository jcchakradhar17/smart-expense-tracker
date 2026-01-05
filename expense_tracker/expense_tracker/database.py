"""
Database layer for expense persistence.

Handles JSON-based file storage for expenses.
"""

import json
import logging
from pathlib import Path
from typing import List, Optional

from .models import Expense
from .config import config

logger = logging.getLogger(__name__)


class ExpenseDatabase:
    """
    Database handler for expense storage and retrieval.
    
    Uses JSON file for persistent storage of expense records.
    """
    
    def __init__(self, db_path: Optional[Path] = None):
        """
        Initialize database with specified or default path.
        
        Args:
            db_path: Path to JSON database file. Uses config default if None.
        """
        self.db_path = db_path or config.db_path
        # Ensure directories exist before using paths
        if db_path is None:
            config._ensure_directories()
        else:
            # If custom path provided, ensure its parent directory exists
            try:
                self.db_path.parent.mkdir(parents=True, exist_ok=True)
            except (PermissionError, OSError):
                pass
        self._expenses: List[Expense] = []
        self._next_id = 1
        self._load()
    
    def _load(self) -> None:
        """Load expenses from JSON file."""
        try:
            if self.db_path.exists():
                with open(self.db_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self._expenses = [
                        Expense.from_dict(expense_data)
                        for expense_data in data.get('expenses', [])
                    ]
                    self._next_id = data.get('next_id', 1)
                    logger.info(f"Loaded {len(self._expenses)} expenses from database")
            else:
                logger.info("Database file not found. Starting with empty database.")
        except (json.JSONDecodeError, KeyError, ValueError) as e:
            logger.error(f"Error loading database: {e}. Starting with empty database.")
            self._expenses = []
            self._next_id = 1
        except IOError as e:
            logger.error(f"IO error loading database: {e}")
            raise
    
    def _save(self) -> None:
        """Save expenses to JSON file."""
        try:
            data = {
                'expenses': [expense.to_dict() for expense in self._expenses],
                'next_id': self._next_id
            }
            
            # Write to temporary file first, then rename (atomic operation)
            temp_path = self.db_path.with_suffix('.tmp')
            with open(temp_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            
            temp_path.replace(self.db_path)
            logger.debug(f"Saved {len(self._expenses)} expenses to database")
        except IOError as e:
            logger.error(f"Error saving database: {e}")
            raise
    
    def add_expense(self, expense: Expense) -> Expense:
        """
        Add a new expense to the database.
        
        Args:
            expense: Expense object to add
            
        Returns:
            Expense with assigned ID
        """
        expense.id = self._next_id
        self._next_id += 1
        self._expenses.append(expense)
        self._save()
        logger.info(f"Added expense: {expense}")
        return expense
    
    def get_expense(self, expense_id: int) -> Optional[Expense]:
        """
        Retrieve expense by ID.
        
        Args:
            expense_id: ID of the expense to retrieve
            
        Returns:
            Expense object if found, None otherwise
        """
        for expense in self._expenses:
            if expense.id == expense_id:
                return expense
        return None
    
    def get_all_expenses(self) -> List[Expense]:
        """
        Retrieve all expenses.
        
        Returns:
            List of all expenses
        """
        return self._expenses.copy()
    
    def update_expense(self, expense_id: int, updated_expense: Expense) -> bool:
        """
        Update an existing expense.
        
        Args:
            expense_id: ID of the expense to update
            updated_expense: Updated expense data
            
        Returns:
            True if expense was updated, False if not found
        """
        for i, expense in enumerate(self._expenses):
            if expense.id == expense_id:
                updated_expense.id = expense_id
                self._expenses[i] = updated_expense
                self._save()
                logger.info(f"Updated expense {expense_id}: {updated_expense}")
                return True
        logger.warning(f"Expense {expense_id} not found for update")
        return False
    
    def delete_expense(self, expense_id: int) -> bool:
        """
        Delete an expense by ID.
        
        Args:
            expense_id: ID of the expense to delete
            
        Returns:
            True if expense was deleted, False if not found
        """
        for i, expense in enumerate(self._expenses):
            if expense.id == expense_id:
                deleted = self._expenses.pop(i)
                self._save()
                logger.info(f"Deleted expense {expense_id}: {deleted}")
                return True
        logger.warning(f"Expense {expense_id} not found for deletion")
        return False
    
    def get_expenses_by_category(self, category: str) -> List[Expense]:
        """
        Retrieve expenses filtered by category.
        
        Args:
            category: Category to filter by
            
        Returns:
            List of expenses in the specified category
        """
        return [exp for exp in self._expenses if exp.category.lower() == category.lower()]
    
    def get_expenses_by_month(self, year: int, month: int) -> List[Expense]:
        """
        Retrieve expenses for a specific month.
        
        Args:
            year: Year (e.g., 2024)
            month: Month (1-12)
            
        Returns:
            List of expenses in the specified month
        """
        month_str = f"{year}-{month:02d}"
        return [
            exp for exp in self._expenses
            if exp.date.startswith(month_str)
        ]
    
    def get_expenses_by_date_range(self, start_date: str, end_date: str) -> List[Expense]:
        """
        Retrieve expenses within a date range.
        
        Args:
            start_date: Start date in YYYY-MM-DD format
            end_date: End date in YYYY-MM-DD format
            
        Returns:
            List of expenses within the date range
        """
        return [
            exp for exp in self._expenses
            if start_date <= exp.date <= end_date
        ]
    
    def clear_all(self) -> None:
        """Clear all expenses from the database."""
        count = len(self._expenses)
        self._expenses = []
        self._next_id = 1
        self._save()
        logger.info(f"Cleared all {count} expenses from database")
