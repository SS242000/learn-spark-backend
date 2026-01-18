from spark_intro_1 import spark
spark_df=spark.read.csv(r"..\files\input.csv",header=True)

spark_df.show()

pandas_df=spark_df.toPandas()


result=pandas_df.groupby('age').count()

print(result)


