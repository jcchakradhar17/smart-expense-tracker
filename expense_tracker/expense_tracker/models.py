"""
Data models for the expense tracker application.

Defines the Expense data class and related structures.
"""

from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Optional


@dataclass
class Expense:
    """
    Represents a single expense record.
    
    Attributes:
        id: Unique identifier for the expense
        date: Date of the expense in YYYY-MM-DD format
        amount: Expense amount (must be positive)
        category: Category of the expense
        description: Optional description of the expense
        created_at: Timestamp when the expense was created
    """
    
    id: int
    date: str
    amount: float
    category: str
    description: Optional[str] = None
    created_at: Optional[str] = None
    
    def __post_init__(self):
        """Validate and set default values after initialization."""
        if self.created_at is None:
            self.created_at = datetime.now().isoformat()
        
        # Ensure amount is rounded to 2 decimal places
        self.amount = round(float(self.amount), 2)
        
        # Ensure date is in correct format
        try:
            datetime.strptime(self.date, "%Y-%m-%d")
        except ValueError as e:
            raise ValueError(f"Invalid date format: {self.date}. Expected YYYY-MM-DD") from e
    
    def to_dict(self) -> dict:
        """
        Convert expense to dictionary format for JSON serialization.
        
        Returns:
            Dictionary representation of the expense
        """
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: dict) -> "Expense":
        """
        Create Expense instance from dictionary.
        
        Args:
            data: Dictionary containing expense data
            
        Returns:
            Expense instance
        """
        return cls(**data)
    
    def __str__(self) -> str:
        """String representation of the expense."""
        desc = f" - {self.description}" if self.description else ""
        return f"[{self.date}] {self.category}: ${self.amount:.2f}{desc}"
