from pyspark.sql import SparkSession


def create_spark_session():

    spark = (
        SparkSession.builder
        .appName("PortfolioOptimizer")
        .getOrCreate()
    )

    return spark

def load_stock_data_spark(
    spark,
    filepath
):

    df = (
        spark.read
        .option("header", True)
        .option("inferSchema", True)
        .csv(filepath)
    )

    return df

def show_dataset_summary(df):

    print("\nSchema\n")
    df.printSchema()

    print("\nRows:", df.count())

    print("\nColumns:")
    print(df.columns)

def calculate_statistics(df):

    return df.describe()