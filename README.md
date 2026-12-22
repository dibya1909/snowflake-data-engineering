# ❄️ Snowflake Employee CDC Data Engineering Project

An end-to-end Change Data Capture (CDC) project built using **Snowflake, SQL, and Python** to capture employee data changes and synchronize data between source and target tables.

This project demonstrates practical data engineering concepts, including Snowflake Streams, Tasks, MERGE operations, incremental data processing, and Python-Snowflake connectivity.

## 📌 Project Overview

The Employee CDC Pipeline captures changes made to employee records in a Snowflake source table and processes those changes using Streams and Tasks.

A Snowflake Stream tracks changes in the source table, while a Snowflake Task automates the processing workflow. MERGE operations help synchronize the target table without repeatedly inserting existing records.

Python scripts are also used to connect to Snowflake, retrieve employee records, perform parameterized inserts, and execute MERGE operations.

## 🏗️ Architecture

```mermaid
flowchart TD
    A["Employee Source Table"] --> B["Snowflake Stream"]
    B --> C["Snowflake Task"]
    C --> D["MERGE Operation"]
    D --> E["Employee Target Table"]
    F["Python Scripts"] --> G["Snowflake Connector"]
    G --> A
    G --> E
    E --> H["Validated Employee Data"]
```

### How the Pipeline Works

1. **Source Table:** Stores employee information such as ID, name, department, and salary.
2. **Snowflake Stream:** Tracks changes made to the source table.
3. **Snowflake Task:** Automates CDC processing when stream data is available.
4. **MERGE Operation:** Applies changes to the target table using matching employee IDs.
5. **Target Table:** Stores the synchronized employee records.
6. **Python Integration:** Connects Python applications to Snowflake for data retrieval and manipulation.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Snowflake | Cloud data warehouse |
| SQL | Database operations and CDC implementation |
| Snowflake Streams | Change tracking |
| Snowflake Tasks | Automated processing |
| MERGE | Incremental data synchronization |
| Python | Database connectivity and data processing |
| Snowflake Connector for Python | Python-Snowflake integration |
| Git & GitHub | Version control and project hosting |
| VS Code | Development environment |

## 📂 Project Structure

```text
snowflake-data-engineering/
│
├── Sql/
│   ├── 01_database_setup.sql
│   ├── 02_source_table.sql
│   ├── 03_stream_creation.sql
│   ├── 04_target_table.sql
│   ├── 05_cdc_task.sql
│   └── 06_cdc_validation.sql
│
├── cdc_pipeline.py
├── fetch_data.py
├── merge_employee.py
├── parameterized_insert.py
├── test_connection.py
│
├── employee_cdc_project.sql
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Project Implementation

### 1. Snowflake SQL Implementation

The SQL implementation is organized into separate files:

- Database and warehouse setup.
- Employee source table creation.
- Stream creation for change tracking.
- Employee target table creation.
- Task creation for automated CDC processing.
- Validation of CDC results.

### 2. Python Implementation

| Python File | Description |
|---|---|
| `test_connection.py` | Tests connectivity between Python and Snowflake. |
| `fetch_data.py` | Retrieves employee records from Snowflake. |
| `parameterized_insert.py` | Demonstrates parameterized SQL operations. |
| `merge_employee.py` | Uses MERGE to insert or update employee records. |
| `cdc_pipeline.py` | Demonstrates Python-based employee data insertion into Snowflake. |

## 🚀 How to Run the Project

### Prerequisites

- Snowflake account
- Python 3.11 or compatible version
- Visual Studio Code
- Git

### Step 1: Clone the Repository

```bash
git clone https://github.com/dibya1909/snowflake-data-engineering.git
```

```bash
cd snowflake-data-engineering
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Snowflake Credentials

Set your Snowflake credentials as environment variables.

In Windows PowerShell:

```powershell
$env:SNOWFLAKE_USER = Read-Host "Snowflake username"
$env:SNOWFLAKE_ACCOUNT = Read-Host "Snowflake account"
$env:SNOWFLAKE_PASSWORD = Read-Host "Snowflake password"
```

Configure the warehouse, database, and schema in the relevant Python connection settings as required.

**Security:** Never upload your Snowflake password or other secrets to GitHub. The `.env` file is excluded through `.gitignore`. The scripts use environment variables for credentials; a `.env` file is not automatically loaded unless a dotenv loader is configured.

### Step 5: Execute Snowflake SQL Files

Run the SQL files in the following order using your Snowflake SQL worksheet:

1. `01_database_setup.sql`
2. `02_source_table.sql`
3. `03_stream_creation.sql`
4. `04_target_table.sql`
5. `05_cdc_task.sql`
6. `06_cdc_validation.sql`

Ensure the database, schema, warehouse, and object names in your Python scripts match your Snowflake setup.

### Step 6: Run Python Scripts

Activate your virtual environment and execute the relevant scripts:

```bash
python test_connection.py
```

```bash
python fetch_data.py
```

```bash
python parameterized_insert.py
```

```bash
python merge_employee.py
```

```bash
python cdc_pipeline.py
```

Run the scripts individually after configuring their respective Snowflake table and connection settings.

## 📊 Key Concepts Demonstrated

- Change Data Capture (CDC)
- Snowflake Streams
- Snowflake Tasks
- Stream offset management
- Incremental data processing
- SQL MERGE operations
- Parameterized SQL queries
- Python database connectivity
- Transaction handling
- Environment variable-based credential management
- Git version control

## 🎯 Project Objective

The objective of this project is to gain practical experience in building a Snowflake-based data processing workflow and understanding how Python and SQL can work together for incremental data synchronization.

## 👩‍💻 Author

**Dibyashree Mahala**

GitHub: [dibya1909](https://github.com/dibya1909)

Project Repository: [Snowflake Data Engineering](https://github.com/dibya1909/snowflake-data-engineering)

---

⭐ If you find this project useful, feel free to explore the repository and its implementation.