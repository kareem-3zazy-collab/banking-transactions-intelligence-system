"""
Data Ingestion Module for the Banking Transactions Intelligence System.

Provides functions to load CSV data into Spark DataFrames
and inspect DataFrame schemas, quality, and statistics.
"""

from pyspark.sql import DataFrame
from pyspark.sql.functions import col, sum as spark_sum


def load_csv_data(spark, file_path):
    """
    Load a CSV file into a Spark DataFrame.

    Args:
        spark (SparkSession): Active Spark session.
        file_path (str): Path to the CSV file.

    Returns:
        DataFrame: Spark DataFrame containing the CSV data.
    """
    df = (
        spark.read
        .option("header", "true")
        .option("inferSchema", "true")
        .csv(file_path)
    )
    return df


def inspect_dataframe(df, name):
    """
    Inspect and print comprehensive information about a Spark DataFrame.

    Prints:
        - Dataset name
        - Schema (column names and data types)
        - Row count
        - Column count
        - Column names
        - First 5 rows
        - Null count per column
        - Duplicate row count

    Args:
        df (DataFrame): Spark DataFrame to inspect.
        name (str): Display name for the dataset.
    """
    separator = "=" * 70

    print(f"\n{separator}")
    print(f"  DATASET INSPECTION: {name}")
    print(f"{separator}")

    # --- Schema ---
    print(f"\n📋 Schema:")
    df.printSchema()

    # --- Row Count ---
    row_count = df.count()
    print(f"📊 Row Count: {row_count:,}")

    # --- Column Count ---
    col_count = len(df.columns)
    print(f"📊 Column Count: {col_count}")

    # --- Column Names ---
    print(f"\n📝 Column Names:")
    for i, col_name in enumerate(df.columns, 1):
        print(f"   {i}. {col_name}")

    # --- First 5 Rows ---
    print(f"\n🔍 First 5 Rows:")
    df.show(5, truncate=False)

    # --- Null Count Per Column ---
    print(f"❌ Null Count Per Column:")
    null_counts = {}
    for c in df.columns:
        null_count = df.filter(col(c).isNull()).count()
        null_counts[c] = null_count
        print(f"   {c}: {null_count:,}")

    # --- Duplicate Row Count ---
    distinct_count = df.distinct().count()
    duplicate_count = row_count - distinct_count
    print(f"\n🔁 Duplicate Row Count: {duplicate_count:,}")
    print(f"   (Total Rows: {row_count:,} | Distinct Rows: {distinct_count:,})")

    print(f"\n{separator}")
    print(f"  END OF INSPECTION: {name}")
    print(f"{separator}\n")
