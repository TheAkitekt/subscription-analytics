# End-to-End Analytics Pipeline

A Python based analytics pipeline that ingests raw data, cleans it, stores it in SQLite, and produces analytical insights.

## Tech Stack
- Python
- SQLite
- pandas

## Goal
Demonstrate real world data analyst skills using Python as the primary driver and SQL for persistence.




# Subscription Analytics Pipeline (Python + SQL)

## Overview
This project simulates a real-world SaaS analytics pipeline built using Python and SQLite.

The system ingests raw CSV subscription data, validates and cleans it in Python,
persists it to a relational database, and computes key business metrics such as
ARPU, active users, and revenue by plan.

The focus is on clean architecture, separation of concerns, and analyst-ready outputs.

---

## Tech Stack
- Python 3
- SQLite
- CSV
- Standard Library 

---

## Project Architecture

- `data/` – raw input data
- `src/ingest.py` – CSV ingestion and validation
- `src/sql_store.py` – database persistence layer
- `src/analytics.py` – analytics and business metrics
- `db/` – persisted SQLite database
- `main.py` – orchestration entry point

---

## Pipeline Flow

CSV → Python Validation → SQLite Storage → Python Analytics

---

## Metrics Implemented
- Total users
- Active users
- Average Revenue Per User (ARPU)
- Revenue by subscription plan
- Top countries by revenue

---

## How to Run

```bash
python main.py

