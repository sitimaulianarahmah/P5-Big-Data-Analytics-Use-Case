from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, IntegerType, StringType, DoubleType

spark = SparkSession.builder \
    .appName("Transportation Streaming") \
    .getOrCreate()

schema = StructType() \
    .add("trip_id", IntegerType()) \
    .add("location", StringType()) \
    .add("fare", DoubleType()) \
    .add("timestamp", StringType())

df = spark.readStream \
    .format("json") \
    .schema(schema) \
    .load("data/stream_data")

query = df.writeStream \
    .format("parquet") \
    .option("path", "data/serving/transportation") \
    .option("checkpointLocation", "data/checkpoint") \
    .start()

query.awaitTermination()