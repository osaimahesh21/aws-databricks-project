import boto3
import yaml
import os
from botocore.exceptions import ClientError
import datetime

# ----------------------------
# Load config YAML
# ----------------------------
def load_pipeline_config():
    config_path = os.path.join(os.path.dirname(__file__), "..", "configs", "pipelines.yaml")

    with open(config_path, "r") as f:
        config = yaml.safe_load(f)

    return config["pipelines"]["customer_pipeline"]


# ----------------------------
# Upload File to S3
# ----------------------------
def upload_file_to_s3(local_file_path, bucket_path):
    s3 = boto3.client("s3")

    # Extract bucket + key
    bucket_name = bucket_path.replace("s3://", "").split("/")[0]

    #s3: // de - lakehouse - dev - us - west - 2 / landing / customers /
    #de - lakehouse - dev - us - west - 2 / landing / customers /
    # de - lakehouse - dev - us - west - 2

    key_prefix = "/".join(bucket_path.replace("s3://", "").split("/")[1:])

    # /  + de - lakehouse - dev - us - west - 2 / landing / customers /
    # landing / customers /



    today = datetime.datetime.now().strftime("%Y/%m/%d")
    key_prefix = f"{key_prefix}{today}/"   # Add trailing slash



    file_name = os.path.basename(local_file_path)
    s3_key = f"{key_prefix}{file_name}"

    print(f"\n🚀 Uploading file to S3...")
    print(f"Local file: {local_file_path}")
    print(f"S3 bucket: {bucket_name}")
    print(f"S3 key: {s3_key}\n")

    try:
        s3.upload_file(local_file_path, bucket_name, s3_key)
        print("✅ Upload successful!")
    except ClientError as e:
        print("❌ Upload failed!")
        print(e)
        raise


# ----------------------------
# MAIN
# ----------------------------
if __name__ == "__main__":

    pipeline = load_pipeline_config()
    landing_path = pipeline["landing_path"]

    # Hardcoded test file (you can change it)
    local_test_file = os.path.join(
        os.path.dirname(__file__),
        "test_data",
        "customers_sample.csv"
    )

    if not os.path.exists(local_test_file):
        print("❌ Test file not found!")
        print(f"Expected: {local_test_file}")
        exit(1)

    upload_file_to_s3(local_test_file, landing_path)