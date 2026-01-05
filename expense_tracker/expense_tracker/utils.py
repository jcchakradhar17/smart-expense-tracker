"""
Utility functions for the expense tracker application.

Includes logging setup, date formatting, and validation helpers.
"""

import logging
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional

from .config import config


def setup_logging(log_level: str = "INFO") -> logging.Logger:
    """
    Set up logging configuration for the application.
    
    Args:
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        
    Returns:
        Configured logger instance
    """
    logger = logging.getLogger("expense_tracker")
    logger.setLevel(getattr(logging, log_level.upper(), logging.INFO))
    
    # Avoid adding multiple handlers
    if not logger.handlers:
        # Console handler
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.DEBUG)
        
        # Formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        console_handler.setFormatter(formatter)
        
        logger.addHandler(console_handler)
    
    return logger


def format_date(date_str: Optional[str] = None) -> str:
    """
    Format date string to YYYY-MM-DD format.
    
    Args:
        date_str: Date string in YYYY-MM-DD format. If None, returns today's date.
        
    Returns:
        Formatted date string
    """
    if date_str:
        try:
            # Validate date format
            datetime.strptime(date_str, "%Y-%m-%d")
            return date_str
        except ValueError:
            raise ValueError(f"Invalid date format: {date_str}. Expected YYYY-MM-DD")
    return datetime.now().strftime("%Y-%m-%d")


def validate_amount(amount: str) -> float:
    """
    Validate and convert amount string to float.
    
    Args:
        amount: Amount as string
        
    Returns:
        Amount as float
        
    Raises:
        ValueError: If amount is invalid or negative
    """
    try:
        value = float(amount)
        if value < 0:
            raise ValueError("Amount cannot be negative")
        return round(value, 2)
    except (ValueError, TypeError) as e:
        raise ValueError(f"Invalid amount: {amount}. Must be a positive number.") from e


def validate_category(category: str, valid_categories: list[str]) -> str:
    """
    Validate expense category.
    
    Args:
        category: Category name
        valid_categories: List of valid categories
        
    Returns:
        Validated category (lowercased)
        
    Raises:
        ValueError: If category is invalid
    """
    category_lower = category.lower().strip()
    if category_lower not in valid_categories:
        raise ValueError(
            f"Invalid category: {category}. "
            f"Valid categories: {', '.join(valid_categories)}"
        )
    return category_lower


def format_currency(amount: float) -> str:
    """
    Format amount as currency string.
    
    Args:
        amount: Amount to format
        
    Returns:
        Formatted currency string (e.g., "$123.45")
    """
    return f"${amount:.2f}"
