"""
Configuration management for the expense tracker application.

Handles environment variables and application settings.
"""

import os
from pathlib import Path
from typing import Optional


class Config:
    """Application configuration class."""
    
    # Default database file path
    DEFAULT_DB_PATH = Path.home() / ".expense_tracker" / "expenses.json"
    
    # Default categories
    DEFAULT_CATEGORIES = [
        "food",
        "travel",
        "bills",
        "entertainment",
        "shopping",
        "health",
        "education",
        "other"
    ]
    
    # CSV export directory
    DEFAULT_EXPORT_DIR = Path.home() / ".expense_tracker" / "exports"
    
    def __init__(self):
        """Initialize configuration with environment variables or defaults."""
        self.db_path = Path(
            os.getenv("EXPENSE_TRACKER_DB_PATH", str(self.DEFAULT_DB_PATH))
        )
        self.export_dir = Path(
            os.getenv("EXPENSE_TRACKER_EXPORT_DIR", str(self.DEFAULT_EXPORT_DIR))
        )
        self.log_level = os.getenv("EXPENSE_TRACKER_LOG_LEVEL", "INFO")
        self._directories_created = False
    
    def _ensure_directories(self) -> None:
        """Ensure directories exist (lazy initialization)."""
        if not self._directories_created:
            try:
                self.db_path.parent.mkdir(parents=True, exist_ok=True)
                self.export_dir.mkdir(parents=True, exist_ok=True)
                self._directories_created = True
            except (PermissionError, OSError):
                # Silently fail for tests - directories will be created when needed
                pass
    
    @property
    def categories(self) -> list[str]:
        """Get list of available expense categories."""
        return self.DEFAULT_CATEGORIES.copy()


# Global configuration instance
config = Config()
