import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

from src.spark_processing import (
    create_spark_session,
    load_stock_data_spark,
    show_dataset_summary,
    calculate_statistics
)

spark = create_spark_session()

df = load_stock_data_spark(
    spark,
    "data/raw/stocks.csv"
)

show_dataset_summary(df)

calculate_statistics(df).show()