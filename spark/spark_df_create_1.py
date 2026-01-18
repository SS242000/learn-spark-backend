from datetime import datetime,time
from pyspark.sql import Row
import pandas as pd

from pyspark.sql import SparkSession

from spark_intro_1 import spark
# spark = (
#     SparkSession.builder            # Starts the builder pattern used to configure the SparkSession.
#         .appName("Spark-Learn")     # Sets the name of the Spark application (useful for monitoring in the Spark UI).
#         .getOrCreate()              # Creates a new SparkSession or retrieves an existing one if already running.
# )

df=spark.createDataFrame([
    Row(a=1,b=2,c="string1"),
    Row(a=2,b=3,c="string2"),
    Row(a=3,b=4,c="string3"),
])

df.show()

# Method 2 : Create a Pyspark df using explicit schema

df=spark.createDataFrame([
    Row(a=1,b=2,c="string1"),
    Row(a=2,b=3,c="string2"),
    Row(a=3,b=4,c="string3"),
],schema='a long, b=double , c=string')

df.show()
# Method 3 : Create a Pyspark df using pandas dataframe

pandas_df=pd.DataFrame({
    'a':[1,2,3],
    'b':[2,3,4],
    'c':['string1','string2','string3']
})

df=spark.createDataFrame(pandas_df)

df.show()