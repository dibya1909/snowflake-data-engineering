import os
import snowflake.connector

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
    # Insert employee using parameterized query
    sql = """
        INSERT INTO EMPLOYEE_CDC_SOURCE
        (EMP_ID, EMP_NAME, DEPARTMENT, SALARY)
        VALUES (%s, %s, %s, %s)
    """

    employee = (9, "Neha", "IT", 60000)

    cursor.execute(sql, employee)

    conn.commit()

    print("Employee inserted successfully!")
    print("Employee:", employee)

except Exception as e:
    conn.rollback()
    print("Error:", e)

finally:
    cursor.close()
    conn.close()
    print("Snowflake connection closed.")