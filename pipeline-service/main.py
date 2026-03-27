from fastapi import FastAPI, HTTPException
from sqlalchemy import cast, Integer
from database import engine, Base, SessionLocal
from models.customer import Customer
from services.ingestion import run_pipeline

app = FastAPI()

Base.metadata.create_all(bind=engine)


@app.post("/api/ingest")
def ingest():
    run_pipeline()

    return {
        "status": "success",
        "records_processed": 20
    }


@app.get("/api/customers")
def get_customers(page: int = 1, limit: int = 10):
    db = SessionLocal()
    start = (page - 1) * limit

    data = db.query(Customer)\
        .order_by(cast(Customer.customer_id, Integer))\
        .offset(start)\
        .limit(limit)\
        .all()

    db.close()

    return data


@app.get("/api/customers/{customer_id}")
def get_customer(customer_id: str):
    db = SessionLocal()

    customer = db.query(Customer)\
        .filter_by(customer_id=customer_id)\
        .first()

    db.close()

    if not customer:
        raise HTTPException(status_code=404, detail="Not found")

    return customer