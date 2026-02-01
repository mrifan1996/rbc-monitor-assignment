import json
import os
from datetime import datetime

# Mocked services and hosts
services = ["httpd", "rabbitMQ", "postgreSQL"]
hosts = ["host1"]  # single server case
status_map = {"httpd": "UP", "rabbitMQ": "UP", "postgreSQL": "UP"}  # assume all UP

# Create output directory
os.makedirs("data", exist_ok=True)

for service in services:
    payload = {
        "service_name": service,
        "service_status": status_map[service],
        "host_name": hosts[0]
    }
    timestamp = datetime.now().strftime("%Y-%m-%dT%H-%M-%S")
    filename = f"data/{service}-status-{timestamp}.json"
    with open(filename, "w") as f:
        json.dump(payload, f, indent=4)
    print(f"Created file: {filename}")
