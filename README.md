# Snowflake Employee CDC Data Engineering Project

## Project Overview
This project demonstrates an end-to-end Change Data Capture (CDC) pipeline using Snowflake and Python.

It captures employee data changes, processes inserts, updates, and deletes, and maintains a target table using Snowflake Streams, Tasks, and MERGE operations.

## Technologies Used
- Snowflake
- SQL
- Python
- Snowflake Python Connector
- Visual Studio Code
- Git and GitHub

## Project Features
- Employee source and target tables
- Snowflake Streams for tracking data changes
- Change Data Capture (CDC)
- MERGE operations for incremental data processing
- Python connectivity with Snowflake
- Parameterized SQL queries
- Automated data synchronization

## Python Scripts
- `test_connection.py` – Tests Snowflake connectivity.
- `fetch_data.py` – Retrieves employee records.
- `parameterized_insert.py` – Inserts employee records using parameters.
- `merge_employee.py` – Performs MERGE operations to avoid duplicate inserts.

## SQL Implementation
The `employee_cdc_project.sql` file contains the SQL implementation of the employee CDC pipeline.

## Project Goal
To build a practical data engineering pipeline that demonstrates incremental data processing and database synchronization using Snowflake and Python.