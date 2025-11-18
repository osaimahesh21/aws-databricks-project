import yaml
from pyspark.sql.functions import *

config = yaml.safe_load(open("/Workspace/configs/pipelines.yaml"))
p = config["pipelines"]["customer_pipeline"]

df = spark.read.format("delta").load(p["bronze_path"])

# Data cleaning example
df_clean = (
    df.dropDuplicates()
      .na.fill("UNKNOWN")
)

# Write to Silver
df_clean.write.format("delta").mode("overwrite").save(p["silver_path"])