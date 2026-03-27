# Customer Data Pipeline (Flask + FastAPI + PostgreSQL)

## Overview

This project implements a simple data pipeline using:

* Flask (mock data API)
* FastAPI (ingestion service)
* PostgreSQL (data storage)
* Docker Compose (orchestration)

Flow: Flask → FastAPI → PostgreSQL → API response

---

## Setup

```bash
docker-compose up --build
```

---

## Test APIs

### 1. Fetch data from Flask

```bash
curl.exe "http://localhost:5000/api/customers?page=1&limit=5"
```

### 2. Ingest data into PostgreSQL

```bash
curl.exe -X POST http://localhost:8000/api/ingest
```

### 3. Fetch data from database

```bash
curl.exe "http://localhost:8000/api/customers?page=1&limit=5"
```

### 4. Get single customer

```bash
curl.exe http://localhost:8000/api/customers/1
```

---

## Features

* JSON-based mock API with pagination
* Data ingestion pipeline
* Upsert into PostgreSQL
* Dockerized services

---

## Notes

* All services run via Docker Compose
* Data is loaded from JSON (not hardcoded)
