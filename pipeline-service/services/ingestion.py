import requests
import dlt
from datetime import datetime

FLASK_URL = "http://mock-server:5000/api/customers"

def fetch_all_customers():
    page = 1
    limit = 10

    while True:
        res = requests.get(f"{FLASK_URL}?page={page}&limit={limit}")
        data = res.json()["data"]

        if not data:
            break

        for record in data:
            # ✅ FIX: convert date_of_birth
            record["date_of_birth"] = datetime.strptime(
                record["date_of_birth"], "%Y-%m-%d"
            ).date()

            # optional (safe)
            record["created_at"] = datetime.fromisoformat(
                record["created_at"]
            )

            yield record

        page += 1


def run_pipeline():
    pipeline = dlt.pipeline(
        pipeline_name="customer_pipeline",
        destination="postgres",
        dataset_name="public"
    )

    load_info = pipeline.run(
        fetch_all_customers(),
        table_name="customers",
        write_disposition="merge",
        primary_key="customer_id"
    )

    return load_info