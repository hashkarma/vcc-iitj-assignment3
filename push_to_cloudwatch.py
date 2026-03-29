import time
from datetime import datetime, timezone
import psutil
import boto3

REGION = "ap-south-1"

cloudwatch = boto3.client("cloudwatch", region_name=REGION)

while True:
    cpu = psutil.cpu_percent(interval=5)
    mem = psutil.virtual_memory().percent

    print(f"CPU={cpu} MEM={mem}")

    cloudwatch.put_metric_data(
        Namespace="VCC/LocalVM",
        MetricData=[
            {
                "MetricName": "GatewayCPUUsage",
                "Timestamp": datetime.now(timezone.utc),
                "Value": cpu,
                "Unit": "Percent"
            },
            {
                "MetricName": "GatewayMemoryUsage",
                "Timestamp": datetime.now(timezone.utc),
                "Value": mem,
                "Unit": "Percent"
            }
        ]
    )

    time.sleep(10)