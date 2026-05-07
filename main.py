"""
Banking Transactions Intelligence System — Main Pipeline Entry Point

Phase 1: Architecture and Data Ingestion
-----------------------------------------
This script:
1. Starts a Spark session
2. Checks if data/customers.csv exists
3. Checks if data/transactions.csv exists
4. Loads both datasets into Spark DataFrames
5. Inspects customers dataset (schema, counts, nulls, duplicates)
6. Inspects transactions dataset (schema, counts, nulls, duplicates)
7. Stops the Spark session
"""

import os
import sys

from src.spark_session import get_spark_session
from src.config import CUSTOMERS_DATA_PATH, TRANSACTIONS_DATA_PATH
from src.ingestion.load_data import load_csv_data, inspect_dataframe


def main():
    """Main pipeline entry point."""

    print("=" * 70)
    print("  🏦 Banking Transactions Intelligence System")
    print("  Phase 1: Architecture and Data Ingestion")
    print("=" * 70)

    # ----------------------------------------------------------
    # Step 1: Check if data files exist
    # ----------------------------------------------------------
    print("\n📁 Step 1: Checking data files...")

    customers_exists = os.path.isfile(CUSTOMERS_DATA_PATH)
    transactions_exists = os.path.isfile(TRANSACTIONS_DATA_PATH)

    if customers_exists:
        print(f"   ✅ Found: {CUSTOMERS_DATA_PATH}")
    else:
        print(f"   ❌ MISSING: {CUSTOMERS_DATA_PATH}")
        print(f"      Please ensure the file exists at: {os.path.abspath(CUSTOMERS_DATA_PATH)}")

    if transactions_exists:
        print(f"   ✅ Found: {TRANSACTIONS_DATA_PATH}")
    else:
        print(f"   ❌ MISSING: {TRANSACTIONS_DATA_PATH}")
        print(f"      Please ensure the file exists at: {os.path.abspath(TRANSACTIONS_DATA_PATH)}")

    if not customers_exists and not transactions_exists:
        print("\n🚫 Both data files are missing. Cannot proceed.")
        print("   Please add customers.csv and transactions.csv to the data/ folder.")
        sys.exit(1)

    # ----------------------------------------------------------
    # Step 2: Start Spark Session
    # ----------------------------------------------------------
    print("\n⚡ Step 2: Starting Spark session...")
    spark = get_spark_session()
    print("   ✅ Spark session started successfully.")
    print(f"   App Name: {spark.sparkContext.appName}")
    print(f"   Spark Version: {spark.version}")

    try:
        # ----------------------------------------------------------
        # Step 3: Load and Inspect Customers Dataset
        # ----------------------------------------------------------
        if customers_exists:
            print("\n📥 Step 3: Loading Customers dataset...")
            customers_df = load_csv_data(spark, CUSTOMERS_DATA_PATH)
            print("   ✅ Customers dataset loaded successfully.")
            inspect_dataframe(customers_df, "Customers (customers.csv)")
        else:
            print("\n⚠️  Step 3: Skipping Customers dataset (file not found).")

        # ----------------------------------------------------------
        # Step 4: Load and Inspect Transactions Dataset
        # ----------------------------------------------------------
        if transactions_exists:
            print("\n📥 Step 4: Loading Transactions dataset...")
            transactions_df = load_csv_data(spark, TRANSACTIONS_DATA_PATH)
            print("   ✅ Transactions dataset loaded successfully.")
            inspect_dataframe(transactions_df, "Transactions (transactions.csv)")
        else:
            print("\n⚠️  Step 4: Skipping Transactions dataset (file not found).")

    except Exception as e:
        print(f"\n🚫 ERROR: An error occurred during processing: {str(e)}")
        raise

    finally:
        # ----------------------------------------------------------
        # Step 5: Stop Spark Session
        # ----------------------------------------------------------
        print("\n🛑 Step 5: Stopping Spark session...")
        spark.stop()
        print("   ✅ Spark session stopped successfully.")

    print("\n" + "=" * 70)
    print("  ✅ Phase 1 Complete: Data Ingestion and Inspection Finished!")
    print("=" * 70)


if __name__ == "__main__":
    main()
