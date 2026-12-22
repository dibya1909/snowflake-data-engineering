
import os
import snowflake.connector

# STEP 1: Read Snowflake credentials securely
user = os.getenv("SNOWFLAKE_USER")
account = os.getenv("SNOWFLAKE_ACCOUNT")
password = os.getenv("SNOWFLAKE_PASSWORD")

conn = None
cur = None

try:
    # STEP 2: Validate credentials
    if not all([user, account, password]):
        raise ValueError(
            "Snowflake credentials are missing. "
            "Please set SNOWFLAKE_USER, SNOWFLAKE_ACCOUNT "
            "and SNOWFLAKE_PASSWORD."
        )

    # STEP 3: Connect to Snowflake
    conn = snowflake.connector.connect(
        user=user,
        account=account,
        password=password,
        role="ACCOUNTADMIN",
        warehouse="STREAM_WH",
        database="STREAMS_PRACTICE_DB",
        schema="PUBLIC",
        server_session_keep_alive=None,
        enable_server_session_keep_alive_auto_detection=True
    )

    print("Connected to Snowflake successfully!")

    # STEP 4: Create cursor
    cur = conn.cursor()

    # STEP 5: Select role and warehouse
    cur.execute("USE ROLE ACCOUNTADMIN")
    cur.execute("USE WAREHOUSE STREAM_WH")

    # STEP 6: Select database and schema
    cur.execute("USE DATABASE STREAMS_PRACTICE_DB")
    cur.execute("USE SCHEMA PUBLIC")

    print("Warehouse, database and schema selected successfully!")

    # STEP 7: Verify session details
    cur.execute("""
        SELECT
            CURRENT_USER(),
            CURRENT_ROLE(),
            CURRENT_WAREHOUSE(),
            CURRENT_DATABASE(),
            CURRENT_SCHEMA()
    """)

    print("\nSnowflake Session Details:")
    print(cur.fetchone())

    # STEP 8: Create employee table if it does not exist
    cur.execute("""
        CREATE TABLE IF NOT EXISTS EMPLOYEE_PYTHON (
            EMP_ID INT,
            EMP_NAME VARCHAR(100),
            DEPARTMENT VARCHAR(50),
            SALARY NUMBER(10,2)
        )
    """)

    print("\nEmployee table is ready!")

    # STEP 9: Insert records without creating duplicate IDs
    cur.execute("""
        MERGE INTO EMPLOYEE_PYTHON AS TARGET
        USING (
            SELECT 1 AS EMP_ID, 'Rahul' AS EMP_NAME,
                   'IT' AS DEPARTMENT, 50000 AS SALARY
            UNION ALL
            SELECT 2, 'Priya', 'HR', 60000
            UNION ALL
            SELECT 3, 'Amit', 'Finance', 55000
            UNION ALL
            SELECT 4, 'Sneha', 'IT', 65000
        ) AS SOURCE
        ON TARGET.EMP_ID = SOURCE.EMP_ID

        WHEN NOT MATCHED THEN
            INSERT (EMP_ID, EMP_NAME, DEPARTMENT, SALARY)
            VALUES (
                SOURCE.EMP_ID,
                SOURCE.EMP_NAME,
                SOURCE.DEPARTMENT,
                SOURCE.SALARY
            )
    """)

    conn.commit()

    print("Employee records verified/inserted successfully!")

    # STEP 10: Fetch employee records
    cur.execute("""
        SELECT EMP_ID, EMP_NAME, DEPARTMENT, SALARY
        FROM EMPLOYEE_PYTHON
        ORDER BY EMP_ID
    """)

    rows = cur.fetchall()

    print("\nEmployee Records")
    print("-" * 65)

    for row in rows:
        print(row)

    print("-" * 65)
    print("Total records:", len(rows))

    print("\nPython to Snowflake connection completed successfully!")

except Exception as e:
    print("\nAn error occurred:")
    print(e)

finally:
    # STEP 11: Close cursor and connection
    if cur is not None:
        cur.close()

    if conn is not None:
        conn.close()

    print("\nSnowflake connection closed.")



