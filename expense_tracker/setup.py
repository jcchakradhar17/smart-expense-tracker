"""
Setup script for Smart Expense Tracker.

This allows the package to be installed via pip.
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README for long description
readme_file = Path(__file__).parent / "README.md"
long_description = readme_file.read_text() if readme_file.exists() else ""

setup(
    name="smart-expense-tracker",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="A CLI-based personal finance management system",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/expense-tracker",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Office/Business :: Financial :: Accounting",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    python_requires=">=3.8",
    install_requires=[
        # No external dependencies - uses only standard library
    ],
    entry_points={
        "console_scripts": [
            "expense-tracker=expense_tracker.main:main",
        ],
    },
    keywords="expense tracker finance budget cli personal finance",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/expense-tracker/issues",
        "Source": "https://github.com/yourusername/expense-tracker",
    },
)
