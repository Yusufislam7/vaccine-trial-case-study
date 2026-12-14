from pyspark.sql import SparkSession
from pyspark.sql.functions import avg, count

spark = SparkSession.builder.appName("VaccineTrial").getOrCreate()
df = spark.read.csv('data/vaccine_trial.csv', header=True, inferSchema=True)

# Agregasi
result = df.groupBy("country").agg(
    count("*").alias("patients"),
    avg("efficacy_score").alias("avg_efficacy")
)
result.show()
result.write.mode("overwrite").parquet("data/output_efficacy")
spark.stop()