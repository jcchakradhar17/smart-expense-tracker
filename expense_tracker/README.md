# Smart Expense Tracker

A professional, CLI-based personal finance management system that allows users to record, categorize, analyze, and export daily expenses. Built with Python 3.x following industry best practices and clean architecture principles.

![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Sample Outputs](#sample-outputs)
- [Testing](#testing)
- [Future Improvements](#future-improvements)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Overview

Smart Expense Tracker is a command-line application designed to help individuals manage their personal finances effectively. The application provides a simple yet powerful interface for tracking daily expenses, categorizing them, generating insightful reports, and exporting data for further analysis.

### Real-World Use Cases

- **Personal Budget Management**: Track daily, weekly, and monthly spending patterns
- **Expense Analysis**: Identify spending trends across different categories
- **Financial Planning**: Export data to CSV for integration with spreadsheet tools
- **Tax Preparation**: Maintain detailed expense records throughout the year
- **Spending Awareness**: Monitor where money is being spent to make informed decisions

## ✨ Features

### Core Features

- ✅ **Add Expenses**: Record expenses with date, amount, category, and optional description
- ✅ **Update Expenses**: Modify existing expense records
- ✅ **Delete Expenses**: Remove unwanted expense entries
- ✅ **View All Expenses**: Display all recorded expenses in a formatted table
- ✅ **Categorize Expenses**: Organize expenses into predefined categories (food, travel, bills, entertainment, shopping, health, education, other)
- ✅ **Monthly Summary**: Generate summaries for specific months showing totals by category
- ✅ **Category Summary**: View total spending per category across all time periods
- ✅ **Export to CSV**: Export expense data to CSV files for external analysis
- ✅ **Search Functionality**: Filter expenses by category or date range
- ✅ **Statistics Dashboard**: View overall expense statistics including totals, averages, and category breakdowns

### Advanced Features

- 🔧 **Command-Line Arguments**: Full support for `argparse` to perform operations via command-line
- 🔧 **Dual Interface**: Both interactive menu-driven and command-line argument modes
- 🔧 **Data Persistence**: JSON-based storage with atomic file operations
- 🔧 **Logging System**: Comprehensive logging instead of print statements
- 🔧 **Type Hints**: Full type annotations for better code maintainability
- 🔧 **Input Validation**: Robust validation for dates, amounts, and categories
- 🔧 **Error Handling**: Comprehensive exception handling throughout the application

## 🛠 Tech Stack

- **Language**: Python 3.8+
- **Standard Libraries Used**:
  - `dataclasses` - Data model definitions
  - `json` - Data persistence
  - `csv` - CSV export functionality
  - `argparse` - Command-line argument parsing
  - `logging` - Application logging
  - `pathlib` - Path operations
  - `datetime` - Date/time handling
  - `unittest` - Unit testing framework

**Note**: This project uses only Python standard library - no external dependencies required!

## 📦 Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Setup Instructions

1. **Clone or download the repository**:
   ```bash
   cd expense_tracker
   ```

2. **Verify Python installation**:
   ```bash
   python3 --version
   # Should show Python 3.8 or higher
   ```

3. **Create a virtual environment (recommended)**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
   
   Note: This project has no external dependencies, so this step may complete instantly.

5. **Verify installation**:
   ```bash
   python3 -m expense_tracker.main --help
   ```

## 🚀 Usage

### Interactive Mode (Menu-Driven)

The easiest way to use the application is through the interactive menu:

```bash
python3 -m expense_tracker.main
```

This will display a menu with options to:
1. Add Expense
2. View All Expenses
3. Update Expense
4. Delete Expense
5. Monthly Summary
6. Category Summary
7. Export to CSV
8. View Statistics
9. Search Expenses
10. Exit

### Command-Line Mode

The application also supports command-line arguments for automation and scripting:

#### Add an Expense
```bash
python3 -m expense_tracker.main add \
  --amount 25.50 \
  --category food \
  --description "Lunch at restaurant" \
  --date 2024-01-15
```

#### List All Expenses
```bash
python3 -m expense_tracker.main list
```

#### Update an Expense
```bash
python3 -m expense_tracker.main update \
  --id 1 \
  --amount 30.00 \
  --category food
```

#### Delete an Expense
```bash
python3 -m expense_tracker.main delete --id 1
```

#### Monthly Summary
```bash
python3 -m expense_tracker.main monthly --year 2024 --month 1
```

#### Category Summary
```bash
# All categories
python3 -m expense_tracker.main category

# Specific category
python3 -m expense_tracker.main category --category food
```

#### Export to CSV
```bash
# Export all expenses
python3 -m expense_tracker.main export --filename expenses_2024.csv

# Export with date filter
python3 -m expense_tracker.main export \
  --filename january_expenses.csv \
  --start-date 2024-01-01 \
  --end-date 2024-01-31
```

#### View Statistics
```bash
python3 -m expense_tracker.main stats
```

### Environment Variables

You can configure the application using environment variables:

```bash
# Set custom database path
export EXPENSE_TRACKER_DB_PATH="/path/to/expenses.json"

# Set custom export directory
export EXPENSE_TRACKER_EXPORT_DIR="/path/to/exports"

# Set log level (DEBUG, INFO, WARNING, ERROR)
export EXPENSE_TRACKER_LOG_LEVEL="INFO"
```

## 📁 Project Structure

```
expense_tracker/
├── expense_tracker/           # Main application package
│   ├── __init__.py           # Package initialization
│   ├── main.py               # Application entry point
│   ├── cli.py                # CLI interface and argument parsing
│   ├── models.py             # Data models (Expense dataclass)
│   ├── database.py           # Database layer (JSON persistence)
│   ├── services.py           # Business logic layer
│   ├── utils.py              # Utility functions (validation, formatting)
│   └── config.py             # Configuration management
├── tests/                    # Test suite
│   ├── __init__.py
│   ├── test_models.py        # Tests for Expense model
│   ├── test_database.py      # Tests for database layer
│   ├── test_services.py      # Tests for service layer
│   └── test_utils.py         # Tests for utility functions
├── requirements.txt          # Python dependencies
├── README.md                 # This file
└── .gitignore               # Git ignore rules
```

### Architecture Overview

The application follows a clean, layered architecture:

1. **Models Layer** (`models.py`): Data structures and domain objects
2. **Database Layer** (`database.py`): Data persistence and retrieval
3. **Service Layer** (`services.py`): Business logic and operations
4. **CLI Layer** (`cli.py`): User interface and interaction
5. **Utils Layer** (`utils.py`): Helper functions and utilities
6. **Config Layer** (`config.py`): Configuration management

## 📊 Sample Outputs

### Main Menu
```
============================================================
          SMART EXPENSE TRACKER - MAIN MENU
============================================================
1.  Add Expense
2.  View All Expenses
3.  Update Expense
4.  Delete Expense
5.  Monthly Summary
6.  Category Summary
7.  Export to CSV
8.  View Statistics
9.  Search Expenses
10. Exit
============================================================
```

### View All Expenses
```
--- All Expenses (5 total) ---
--------------------------------------------------------------------------------
ID    Date         Category        Amount       Description                    
--------------------------------------------------------------------------------
1     2024-01-15   food             $25.50      Lunch at restaurant            
2     2024-01-16   travel           $50.00      Taxi fare                      
3     2024-01-17   bills            $100.00     Electricity bill               
4     2024-01-18   food             $15.75      Groceries                      
5     2024-01-19   entertainment    $30.00      Movie tickets                  
--------------------------------------------------------------------------------
TOTAL                           $221.25
```

### Monthly Summary
```
--- Monthly Summary (2024-01) ---
--------------------------------------------------
Food                   $41.25        
Bills                  $100.00       
Travel                 $50.00        
Entertainment          $30.00        
--------------------------------------------------
TOTAL                  $221.25
```

### Statistics
```
--- Overall Statistics ---
--------------------------------------------------
Total Expenses:        5
Total Amount:          $221.25
Average Amount:        $44.25
Categories Used:       4

Expenses by Category:
  Bills               1
  Entertainment       1
  Food                2
  Travel              1
```

## 🧪 Testing

The project includes comprehensive unit tests using Python's `unittest` framework.

### Run All Tests
```bash
python3 -m unittest discover -s tests -p "test_*.py"
```

### Run Specific Test File
```bash
python3 -m unittest tests.test_models
python3 -m unittest tests.test_database
python3 -m unittest tests.test_services
python3 -m unittest tests.test_utils
```

### Run with Verbose Output
```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
```

### Expected Test Results
All tests should pass with output like:
```
Ran XX tests in X.XXXs

OK
```

## 🔮 Future Improvements

### Potential Enhancements

- **Database Backend**: Add SQLite support for better performance with large datasets
- **Web Interface**: Create a web-based UI using Flask or Django
- **Data Visualization**: Add charts and graphs for expense trends
- **Budget Management**: Set budgets per category with alerts
- **Recurring Expenses**: Support for recurring bills and subscriptions
- **Multi-Currency Support**: Handle expenses in different currencies
- **Receipt Scanning**: OCR integration for automatic expense entry
- **Cloud Sync**: Sync data across multiple devices
- **Email Reports**: Scheduled email summaries
- **Mobile App**: Native mobile application for on-the-go expense tracking
- **Data Analytics**: Advanced analytics and spending predictions
- **Export Formats**: Support for JSON, Excel, and PDF exports
- **Tagging System**: Add tags to expenses for better organization
- **Photo Attachments**: Attach receipt photos to expenses

## 🤝 Contributing

Contributions are welcome! If you'd like to contribute:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Code Style Guidelines

- Follow PEP 8 style guide
- Use type hints for all function signatures
- Write docstrings for all classes and functions
- Include unit tests for new features
- Ensure all tests pass before submitting

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 👨‍💻 Author

Created as a professional portfolio project demonstrating:
- Clean code architecture
- Industry-standard practices
- Comprehensive testing
- Professional documentation
- Real-world problem solving

## 🙏 Acknowledgments

- Built with Python's standard library
- Inspired by the need for simple, effective personal finance management
- Designed for learning and portfolio demonstration

---

**Note**: This project is designed as a portfolio piece to showcase software engineering skills including clean architecture, testing, documentation, and best practices. It's suitable for demonstrating capabilities to potential employers and for learning purposes.
