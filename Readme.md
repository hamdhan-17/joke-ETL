# Joke ETL Pipeline

## Overview

This project extracts random jokes from a public Joke API, transforms the data into a structured format, and loads it into a PostgreSQL database. The pipeline is automated using Apache Airflow.

## Technologies Used

* Python
* Requests
* PostgreSQL
* Psycopg2
* Apache Airflow
* Docker
* Git & GitHub

## ETL Workflow

Joke API

↓

Extract

↓

Transform

↓

Load

↓

PostgreSQL

↓

Apache Airflow Automation

## Data Collected

The pipeline collects:

* Joke Type
* Setup
* Punchline
* Recorded Timestamp

## Project Files

### joke_etl.py

Main ETL script that extracts jokes from the API, transforms the data, and loads it into PostgreSQL.

### test_api.py

Used to test API responses before implementing the ETL pipeline.

### joke_etl_dag.py

Apache Airflow DAG used to automate the ETL process.

## Database

Database Name: joke_db

Table Name: jokes_data

Columns:

* id
* joke_type
* setup
* punchline
* recorded_at

## How to Run

### Activate Virtual Environment

```bash
source venv/bin/activate
```

### Run the ETL Script

```bash
python joke_etl.py
```

### Verify Data in PostgreSQL

```sql
SELECT * FROM jokes_data;
```

## Apache Airflow Integration

The ETL pipeline is scheduled and executed using Apache Airflow. The DAG triggers the ETL script automatically and loads new joke records into PostgreSQL.

## Learning Outcomes

Through this project, I learned:

* API Integration
* JSON Data Processing
* PostgreSQL Database Operations
* ETL Pipeline Development
* Apache Airflow Automation
* Docker-Based Airflow Setup
* Git and GitHub Workflow

## Future Improvements

* Collect jokes from multiple categories
* Add duplicate detection
* Create a joke analytics dashboard
* Store API response history
* Add logging and monitoring

## Author

Hamdhan Hussain

LinkedIn: http://linkedin.com/in/hamdhan-hussain
