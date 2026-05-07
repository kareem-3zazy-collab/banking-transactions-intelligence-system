"""
Configuration module for the Banking Transactions Intelligence System.

Defines path constants and project-wide settings.
"""

import os

# ============================================================
# Data Path Constants
# ============================================================

# Raw data paths (relative to project root)
CUSTOMERS_DATA_PATH = "data/customers.csv"
TRANSACTIONS_DATA_PATH = "data/transactions.csv"

# Processed data directory
PROCESSED_DATA_DIR = "data/processed"

# Output data directory
OUTPUT_DATA_DIR = "data/output"

# Reports directory
REPORTS_DIR = "reports"

# ============================================================
# Spark Configuration
# ============================================================

APP_NAME = "Banking Transactions Intelligence System"

# ============================================================
# Helper Functions
# ============================================================


def get_absolute_path(relative_path):
    """
    Convert a relative path to an absolute path based on the project root.

    Args:
        relative_path (str): Path relative to the project root.

    Returns:
        str: Absolute path.
    """
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(project_root, relative_path)
