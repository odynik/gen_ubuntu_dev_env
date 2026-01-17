import os
import sys

# Set the Python executable for PySpark
os.environ["PYSPARK_PYTHON"] = sys.executable

# Test PySpark import and version
import pyspark
print("PySpark version:", pyspark.__version__)

# Test SparkSession creation (same pattern as architecture sections)
from pyspark.sql import SparkSession

spark = (SparkSession.builder
    .appName("SetupTest")
    .master("local[*]")
    .config("spark.driver.memory", "2g")
    .getOrCreate()
)

print("SparkSession created successfully")
print("Application name:", spark.sparkContext.appName)
print("Running in mode:", spark.sparkContext.master)
print("Default partitions:", spark.sparkContext.defaultParallelism)

# Test with daily show data (same as lazy evaluation example)
daily_show_rdd = spark.sparkContext.textFile("daily_show.tsv")
print("RDD created:", daily_show_rdd)

# Use the same action from the architecture section
sample_data = daily_show_rdd.take(3)
print("Sample data retrieved:")
for line in sample_data:
    print(line)

# Clean shutdown
spark.stop()
print("SparkSession stopped successfully")