from flask import Flask, request, jsonify
from datetime import datetime
import os
import json

app = Flask(__name__)

DATA_DIR = "./data"
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

# Mocked in-memory Elasticsearch
elasticsearch_mock = []

@app.route("/add", methods=["POST"])
def add_status():
    payload = request.json
    if not payload:
        return jsonify({"error": "No JSON provided"}), 400
    timestamp = datetime.now().strftime("%Y-%m-%dT%H-%M-%S")
    filename = f"{payload['service_name']}-status-{timestamp}.json"
    filepath = os.path.join(DATA_DIR, filename)
    with open(filepath, "w") as f:
        json.dump(payload, f, indent=4)
    elasticsearch_mock.append(payload)
    return jsonify({"message": "Added to ES mock", "file": filename}), 201

@app.route("/healthcheck", methods=["GET"])
def healthcheck():
    app_status = "UP" if all(s.get("service_status") == "UP" for s in elasticsearch_mock) else "DOWN"
    return jsonify({
        "application_status": app_status,
        "services": elasticsearch_mock
    })

@app.route("/healthcheck/<service_name>", methods=["GET"])
def healthcheck_service(service_name):
    for service in elasticsearch_mock:
        if service["service_name"] == service_name:
            return jsonify(service)
    return jsonify({"service_name": service_name, "service_status": "UNKNOWN"}), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
