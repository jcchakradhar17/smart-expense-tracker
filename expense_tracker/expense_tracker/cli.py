"""
Command-line interface for the expense tracker application.

Provides both interactive menu-driven interface and command-line arguments.
"""

import argparse
import logging
import sys
from datetime import datetime
from typing import Optional

from .services import ExpenseService
from .utils import setup_logging, format_currency
from .config import config

logger = logging.getLogger(__name__)


class ExpenseTrackerCLI:
    """
    CLI interface for expense tracker.
    
    Supports both interactive menu and command-line arguments.
    """
    
    def __init__(self, service: Optional[ExpenseService] = None):
        """
        Initialize CLI with expense service.
        
        Args:
            service: ExpenseService instance. Creates new one if None.
        """
        self.service = service or ExpenseService()
        setup_logging(config.log_level)
    
    def display_menu(self) -> None:
        """Display the main menu options."""
        print("\n" + "=" * 60)
        print("          SMART EXPENSE TRACKER - MAIN MENU")
        print("=" * 60)
        print("1.  Add Expense")
        print("2.  View All Expenses")
        print("3.  Update Expense")
        print("4.  Delete Expense")
        print("5.  Monthly Summary")
        print("6.  Category Summary")
        print("7.  Export to CSV")
        print("8.  View Statistics")
        print("9.  Search Expenses")
        print("10. Exit")
        print("=" * 60)
    
    def add_expense_interactive(self) -> None:
        """Interactive prompt to add a new expense."""
        try:
            print("\n--- Add New Expense ---")
            
            date = input("Date (YYYY-MM-DD) [Enter for today]: ").strip()
            if not date:
                date = datetime.now().strftime("%Y-%m-%d")
            
            amount = input("Amount: $").strip()
            if not amount:
                print("Error: Amount is required.")
                return
            
            print(f"\nAvailable categories: {', '.join(self.service.categories)}")
            category = input("Category: ").strip()
            if not category:
                print("Error: Category is required.")
                return
            
            description = input("Description (optional): ").strip()
            
            expense = self.service.add_expense(date, amount, category, description)
            print(f"\n✓ Expense added successfully!")
            print(f"  {expense}")
            
        except ValueError as e:
            print(f"\n✗ Error: {e}")
            logger.error(f"Error adding expense: {e}")
        except Exception as e:
            print(f"\n✗ Unexpected error: {e}")
            logger.exception("Unexpected error adding expense")
    
    def view_all_expenses(self) -> None:
        """Display all expenses."""
        expenses = self.service.get_all_expenses()
        
        if not expenses:
            print("\nNo expenses found.")
            return
        
        print(f"\n--- All Expenses ({len(expenses)} total) ---")
        print("-" * 80)
        print(f"{'ID':<5} {'Date':<12} {'Category':<15} {'Amount':<12} {'Description':<30}")
        print("-" * 80)
        
        for expense in expenses:
            desc = expense.description or ""
            if len(desc) > 28:
                desc = desc[:25] + "..."
            print(
                f"{expense.id:<5} {expense.date:<12} {expense.category:<15} "
                f"{format_currency(expense.amount):<12} {desc:<30}"
            )
        
        total = sum(exp.amount for exp in expenses)
        print("-" * 80)
        print(f"{'TOTAL':<5} {'':<12} {'':<15} {format_currency(total):<12}")
    
    def update_expense_interactive(self) -> None:
        """Interactive prompt to update an expense."""
        try:
            print("\n--- Update Expense ---")
            expense_id = input("Enter expense ID to update: ").strip()
            
            if not expense_id:
                print("Error: Expense ID is required.")
                return
            
            expense_id = int(expense_id)
            expense = self.service.get_expense(expense_id)
            
            if not expense:
                print(f"Error: Expense with ID {expense_id} not found.")
                return
            
            print(f"\nCurrent expense: {expense}")
            print("(Press Enter to keep current value)\n")
            
            date = input(f"Date [{expense.date}]: ").strip()
            amount = input(f"Amount [${expense.amount}]: ").strip()
            
            print(f"\nAvailable categories: {', '.join(self.service.categories)}")
            category = input(f"Category [{expense.category}]: ").strip()
            
            description = input(f"Description [{expense.description or '(none)'}]: ").strip()
            
            # Update only if values were provided
            success = self.service.update_expense(
                expense_id,
                date if date else None,
                amount if amount else None,
                category if category else None,
                description if description else None
            )
            
            if success:
                print("\n✓ Expense updated successfully!")
                print(f"  {self.service.get_expense(expense_id)}")
            else:
                print("\n✗ Error updating expense.")
                
        except ValueError as e:
            print(f"\n✗ Error: {e}")
            logger.error(f"Error updating expense: {e}")
        except Exception as e:
            print(f"\n✗ Unexpected error: {e}")
            logger.exception("Unexpected error updating expense")
    
    def delete_expense_interactive(self) -> None:
        """Interactive prompt to delete an expense."""
        try:
            print("\n--- Delete Expense ---")
            expense_id = input("Enter expense ID to delete: ").strip()
            
            if not expense_id:
                print("Error: Expense ID is required.")
                return
            
            expense_id = int(expense_id)
            expense = self.service.get_expense(expense_id)
            
            if not expense:
                print(f"Error: Expense with ID {expense_id} not found.")
                return
            
            print(f"\nExpense to delete: {expense}")
            confirm = input("Are you sure? (yes/no): ").strip().lower()
            
            if confirm == 'yes':
                success = self.service.delete_expense(expense_id)
                if success:
                    print("\n✓ Expense deleted successfully!")
                else:
                    print("\n✗ Error deleting expense.")
            else:
                print("Deletion cancelled.")
                
        except ValueError as e:
            print(f"\n✗ Error: {e}")
            logger.error(f"Error deleting expense: {e}")
        except Exception as e:
            print(f"\n✗ Unexpected error: {e}")
            logger.exception("Unexpected error deleting expense")
    
    def show_monthly_summary(self) -> None:
        """Display monthly expense summary."""
        try:
            year_input = input("\nEnter year (e.g., 2024) [Enter for current year]: ").strip()
            month_input = input("Enter month (1-12) [Enter for current month]: ").strip()
            
            now = datetime.now()
            year = int(year_input) if year_input else now.year
            month = int(month_input) if month_input else now.month
            
            if not (1 <= month <= 12):
                print("Error: Month must be between 1 and 12.")
                return
            
            summary = self.service.get_monthly_summary(year, month)
            
            print(f"\n--- Monthly Summary ({year}-{month:02d}) ---")
            print("-" * 50)
            
            for category, amount in sorted(summary.items()):
                if category != 'total':
                    print(f"{category.capitalize():<20} {format_currency(amount):<15}")
            
            print("-" * 50)
            print(f"{'TOTAL':<20} {format_currency(summary['total']):<15}")
            
        except ValueError as e:
            print(f"\n✗ Error: {e}")
            logger.error(f"Error showing monthly summary: {e}")
    
    def show_category_summary(self) -> None:
        """Display category-wise summary."""
        try:
            category_input = input(
                "\nEnter category [Enter for all categories]: "
            ).strip()
            
            category = category_input if category_input else None
            summary = self.service.get_category_summary(category)
            
            print("\n--- Category Summary ---")
            print("-" * 50)
            print(f"{'Category':<20} {'Total Amount':<15}")
            print("-" * 50)
            
            total = 0.0
            for cat, amount in sorted(summary.items()):
                print(f"{cat.capitalize():<20} {format_currency(amount):<15}")
                total += amount
            
            if len(summary) > 1:
                print("-" * 50)
                print(f"{'TOTAL':<20} {format_currency(total):<15}")
            
        except Exception as e:
            print(f"\n✗ Unexpected error: {e}")
            logger.exception("Error showing category summary")
    
    def export_csv_interactive(self) -> None:
        """Interactive prompt to export expenses to CSV."""
        try:
            filename = input("\nEnter filename [Enter for auto-generated]: ").strip()
            filename = filename if filename else None
            
            use_date_range = input("Filter by date range? (yes/no) [no]: ").strip().lower()
            
            start_date = None
            end_date = None
            
            if use_date_range == 'yes':
                start_date = input("Start date (YYYY-MM-DD): ").strip()
                end_date = input("End date (YYYY-MM-DD): ").strip()
            
            filepath = self.service.export_to_csv(filename, start_date, end_date)
            print(f"\n✓ Expenses exported successfully to: {filepath}")
            
        except Exception as e:
            print(f"\n✗ Error: {e}")
            logger.exception("Error exporting to CSV")
    
    def show_statistics(self) -> None:
        """Display overall statistics."""
        stats = self.service.get_statistics()
        
        print("\n--- Overall Statistics ---")
        print("-" * 50)
        print(f"Total Expenses:        {stats['total_expenses']}")
        print(f"Total Amount:          {format_currency(stats['total_amount'])}")
        print(f"Average Amount:        {format_currency(stats['average_amount'])}")
        print(f"Categories Used:       {stats['categories_used']}")
        
        if stats['category_count']:
            print("\nExpenses by Category:")
            for category, count in sorted(stats['category_count'].items()):
                print(f"  {category.capitalize():<15} {count}")
    
    def search_expenses(self) -> None:
        """Search expenses by category or date range."""
        try:
            print("\n--- Search Expenses ---")
            print("1. By category")
            print("2. By date range")
            choice = input("Choose search option (1-2): ").strip()
            
            expenses = []
            
            if choice == '1':
                print(f"\nAvailable categories: {', '.join(self.service.categories)}")
                category = input("Enter category: ").strip()
                if category:
                    expenses = self.service.db.get_expenses_by_category(category)
            
            elif choice == '2':
                start_date = input("Start date (YYYY-MM-DD): ").strip()
                end_date = input("End date (YYYY-MM-DD): ").strip()
                if start_date and end_date:
                    expenses = self.service.db.get_expenses_by_date_range(
                        start_date, end_date
                    )
            
            if expenses:
                print(f"\n--- Found {len(expenses)} expenses ---")
                print("-" * 80)
                for expense in expenses:
                    print(f"  {expense}")
                total = sum(exp.amount for exp in expenses)
                print(f"\nTotal: {format_currency(total)}")
            else:
                print("\nNo expenses found.")
                
        except Exception as e:
            print(f"\n✗ Error: {e}")
            logger.exception("Error searching expenses")
    
    def run_interactive(self) -> None:
        """Run the interactive menu-driven interface."""
        while True:
            try:
                self.display_menu()
                choice = input("\nEnter your choice (1-10): ").strip()
                
                if choice == '1':
                    self.add_expense_interactive()
                elif choice == '2':
                    self.view_all_expenses()
                elif choice == '3':
                    self.update_expense_interactive()
                elif choice == '4':
                    self.delete_expense_interactive()
                elif choice == '5':
                    self.show_monthly_summary()
                elif choice == '6':
                    self.show_category_summary()
                elif choice == '7':
                    self.export_csv_interactive()
                elif choice == '8':
                    self.show_statistics()
                elif choice == '9':
                    self.search_expenses()
                elif choice == '10':
                    print("\nThank you for using Smart Expense Tracker!")
                    break
                else:
                    print("\nInvalid choice. Please enter a number between 1-10.")
                
                input("\nPress Enter to continue...")
                
            except KeyboardInterrupt:
                print("\n\nExiting...")
                break
            except Exception as e:
                print(f"\n✗ Unexpected error: {e}")
                logger.exception("Unexpected error in interactive mode")
                input("\nPress Enter to continue...")
    
    def handle_command_line_args(self, args: argparse.Namespace) -> None:
        """
        Handle command-line arguments.
        
        Args:
            args: Parsed command-line arguments
        """
        try:
            if args.command == 'add':
                expense = self.service.add_expense(
                    args.date or datetime.now().strftime("%Y-%m-%d"),
                    args.amount,
                    args.category,
                    args.description
                )
                print(f"✓ Expense added: {expense}")
            
            elif args.command == 'list':
                expenses = self.service.get_all_expenses()
                if expenses:
                    self.view_all_expenses()
                else:
                    print("No expenses found.")
            
            elif args.command == 'update':
                success = self.service.update_expense(
                    args.id,
                    args.date,
                    args.amount,
                    args.category,
                    args.description
                )
                if success:
                    print(f"✓ Expense {args.id} updated successfully.")
                else:
                    print(f"✗ Expense {args.id} not found.")
            
            elif args.command == 'delete':
                expense = self.service.get_expense(args.id)
                if expense and (not args.force or input(f"Delete {expense}? (yes/no): ").lower() == 'yes'):
                    success = self.service.delete_expense(args.id)
                    if success:
                        print(f"✓ Expense {args.id} deleted successfully.")
                    else:
                        print(f"✗ Expense {args.id} not found.")
                elif not expense:
                    print(f"✗ Expense {args.id} not found.")
            
            elif args.command == 'monthly':
                now = datetime.now()
                year = args.year or now.year
                month = args.month or now.month
                summary = self.service.get_monthly_summary(year, month)
                
                print(f"\nMonthly Summary ({year}-{month:02d}):")
                for category, amount in sorted(summary.items()):
                    if category != 'total':
                        print(f"  {category.capitalize():<20} {format_currency(amount)}")
                print(f"  {'TOTAL':<20} {format_currency(summary['total'])}")
            
            elif args.command == 'category':
                summary = self.service.get_category_summary(args.category)
                print("\nCategory Summary:")
                for category, amount in sorted(summary.items()):
                    print(f"  {category.capitalize():<20} {format_currency(amount)}")
            
            elif args.command == 'export':
                filepath = self.service.export_to_csv(
                    args.filename,
                    args.start_date,
                    args.end_date
                )
                print(f"✓ Exported to: {filepath}")
            
            elif args.command == 'stats':
                self.show_statistics()
        
        except Exception as e:
            print(f"✗ Error: {e}")
            logger.exception(f"Error executing command: {args.command}")
            sys.exit(1)


def create_parser() -> argparse.ArgumentParser:
    """
    Create command-line argument parser.
    
    Returns:
        Configured ArgumentParser instance
    """
    parser = argparse.ArgumentParser(
        description="Smart Expense Tracker - CLI-based personal finance management",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Add an expense
  python -m expense_tracker.main add --amount 25.50 --category food --description "Lunch"
  
  # List all expenses
  python -m expense_tracker.main list
  
  # Monthly summary
  python -m expense_tracker.main monthly --year 2024 --month 3
  
  # Export to CSV
  python -m expense_tracker.main export --filename expenses.csv
  
  # Run interactive mode
  python -m expense_tracker.main
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Command to execute')
    
    # Add command
    add_parser = subparsers.add_parser('add', help='Add a new expense')
    add_parser.add_argument('--date', type=str, help='Date (YYYY-MM-DD)')
    add_parser.add_argument('--amount', type=str, required=True, help='Amount')
    add_parser.add_argument('--category', type=str, required=True, help='Category')
    add_parser.add_argument('--description', type=str, help='Description')
    
    # List command
    subparsers.add_parser('list', help='List all expenses')
    
    # Update command
    update_parser = subparsers.add_parser('update', help='Update an expense')
    update_parser.add_argument('--id', type=int, required=True, help='Expense ID')
    update_parser.add_argument('--date', type=str, help='New date')
    update_parser.add_argument('--amount', type=str, help='New amount')
    update_parser.add_argument('--category', type=str, help='New category')
    update_parser.add_argument('--description', type=str, help='New description')
    
    # Delete command
    delete_parser = subparsers.add_parser('delete', help='Delete an expense')
    delete_parser.add_argument('--id', type=int, required=True, help='Expense ID')
    delete_parser.add_argument('--force', action='store_true', help='Skip confirmation')
    
    # Monthly command
    monthly_parser = subparsers.add_parser('monthly', help='Show monthly summary')
    monthly_parser.add_argument('--year', type=int, help='Year (default: current year)')
    monthly_parser.add_argument('--month', type=int, help='Month 1-12 (default: current month)')
    
    # Category command
    category_parser = subparsers.add_parser('category', help='Show category summary')
    category_parser.add_argument('--category', type=str, help='Specific category (optional)')
    
    # Export command
    export_parser = subparsers.add_parser('export', help='Export expenses to CSV')
    export_parser.add_argument('--filename', type=str, help='Output filename')
    export_parser.add_argument('--start-date', type=str, dest='start_date', help='Start date filter')
    export_parser.add_argument('--end-date', type=str, dest='end_date', help='End date filter')
    
    # Stats command
    subparsers.add_parser('stats', help='Show overall statistics')
    
    return parser


def main():
    """Main entry point for CLI."""
    parser = create_parser()
    args = parser.parse_args()
    
    cli = ExpenseTrackerCLI()
    
    # If no command provided, run interactive mode
    if not args.command:
        cli.run_interactive()
    else:
        cli.handle_command_line_args(args)
