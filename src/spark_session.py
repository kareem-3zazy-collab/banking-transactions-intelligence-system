"""
Spark Session Factory for the Banking Transactions Intelligence System.

Provides a reusable function to create and configure a SparkSession
suitable for local development.
"""

from pyspark.sql import SparkSession


def get_spark_session(app_name="Banking Transactions Intelligence System"):
    """
    Create and return a configured SparkSession for local development.

    Args:
        app_name (str): Name of the Spark application.

    Returns:
        SparkSession: A configured SparkSession instance.
    """
    spark = (
        SparkSession.builder
        .appName(app_name)
        .master("local[*]")
        .config("spark.sql.shuffle.partitions", "8")
        .config("spark.driver.memory", "2g")
        .config("spark.sql.legacy.timeParserPolicy", "LEGACY")
        .config("spark.ui.showConsoleProgress", "false")
        .getOrCreate()
    )

    # Set log level to reduce console noise
    spark.sparkContext.setLogLevel("WARN")

    return spark
