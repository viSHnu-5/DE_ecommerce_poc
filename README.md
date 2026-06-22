# E-commerce Data Pipeline

## Overview
Built an end-to-end ETL pipeline to process e-commerce data and load it into PostgreSQL.

## Architecture
- Extract: Read raw CSV data
- Transform: Clean and prepare data
- Load: Store in PostgreSQL using upsert logic

## Features
- Incremental data processing using timestamp filtering
- Data transformation using Pandas
- Upsert logic using PostgreSQL ON CONFLICT
- Config-driven setup using YAML

## Tech Stack
- Python
- Pandas
- PostgreSQL
- Airflow (basic DAG)

## How to Run
python scripts/extract.py