import yaml
from pyspark.sql.functions import current_timestamp

#Load YAML config
config = yaml.safe_load(open("/Workspace/configs/pipelines.yaml"))
p = config["pipelines"]["customer_pipeline"]

#Reading landing files

df = (
    spark.read
            .format(p['file_format'])
            .option('header', p['header'])
            .option('inferSchema', p['inferSchema'])
            .load(p['landing_path'])

)

#Add meatadata
df = df.withColumn("_ingest_ts", current_timestamp())

#write to Bronze(delta)

df.write.format("delta").mode("overwrite").save(p['bronze_path'])