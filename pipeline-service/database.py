from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os
import time

DATABASE_URL = os.getenv("DATABASE_URL")

# Retry logic for DB connection
for i in range(10):
    try:
        engine = create_engine(DATABASE_URL)
        engine.connect()
        print("✅ Connected to DB")
        break
    except Exception as e:
        print(f"⏳ DB not ready, retrying... ({i})")
        time.sleep(3)

SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()