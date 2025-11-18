import yaml
from pyspark.sql.functions import *

config = yaml.safe_load(open("/Workspace/configs/pipelines.yaml"))
p = config["pipelines"]["customer_pipeline"]

df = spark.read.format("delta").load(p["silver_path"])

# Create business KPI (example)
gold_df = df.groupBy("country").count().withColumnRenamed("count", "customer_count")

# Write to Gold
gold_df.write.format("delta").mode("overwrite").save(p["gold_path"])