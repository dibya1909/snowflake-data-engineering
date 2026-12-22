
import os
import snowflake.connector

# Step 1: Connect to Snowflake using hidden credentials
conn = snowflake.connector.connect(
    user=os.getenv("SNOWFLAKE_USER"),
    account=os.getenv("SNOWFLAKE_ACCOUNT"),
    password=os.getenv("SNOWFLAKE_PASSWORD"),
    warehouse="STREAM_PRACTICE_WH",
    database="STREAMS_PRACTICE_DB",
    schema="STREAMS_PRACTICE_SCHEMA",
    role="ACCOUNTADMIN"
)

print("Connected to Snowflake successfully!")

cursor = conn.cursor()

try:
    # Step 2: Parameterized MERGE query
    sql = """
    MERGE INTO EMPLOYEE_SOURCE AS TARGET
    USING (
        SELECT
            %s AS ID,
            %s AS NAME,
            %s AS DEPARTMENT,
            %s AS SALARY
    ) AS SOURCE
    ON TARGET.ID = SOURCE.ID

    WHEN NOT MATCHED THEN
        INSERT (ID, NAME, DEPARTMENT, SALARY)
        VALUES (
            SOURCE.ID,
            SOURCE.NAME,
            SOURCE.DEPARTMENT,
            SOURCE.SALARY
        )
    """

    # Step 3: Python variables
    values = (5, "Arjun", "IT", 70000)

    # Step 4: Execute MERGE
    cursor.execute(sql, values)
    conn.commit()

    print("Merge executed successfully!")

    # Step 5: Fetch employee records
    cursor.execute("""
        SELECT *
        FROM EMPLOYEE_SOURCE
        ORDER BY ID
    """)

    records = cursor.fetchall()

    for record in records:
        print(record)

    print("Total records:", len(records))

except Exception as e:
    conn.rollback()
    print("Error:", e)

finally:
    cursor.close()
    conn.close()
    print("Snowflake connection closed.")

