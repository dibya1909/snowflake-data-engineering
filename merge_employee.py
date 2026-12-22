import os
import snowflake.connector

# STEP 1: Connect to Snowflake
conn = snowflake.connector.connect(
    user=os.getenv("SNOWFLAKE_USER"),
    password=os.getenv("SNOWFLAKE_PASSWORD"),
    account=os.getenv("SNOWFLAKE_ACCOUNT"),
    warehouse=os.getenv("SNOWFLAKE_WAREHOUSE"),
    database=os.getenv("SNOWFLAKE_DATABASE"),
    schema=os.getenv("SNOWFLAKE_SCHEMA"),
    enable_server_session_keep_alive_auto_detection=True
)

print("Connected to Snowflake successfully!")

cursor = conn.cursor()

try:

    # STEP 2: Prepare MERGE query
    sql = """
    MERGE INTO EMPLOYEE_SOURCE T

    USING (
        SELECT
            %s AS ID,
            %s AS NAME,
            %s AS DEPARTMENT,
            %s AS SALARY
    ) S

    ON T.ID = S.ID

    WHEN MATCHED THEN
        UPDATE SET
            T.NAME = S.NAME,
            T.DEPARTMENT = S.DEPARTMENT,
            T.SALARY = S.SALARY

    WHEN NOT MATCHED THEN
        INSERT (ID, NAME, DEPARTMENT, SALARY)
        VALUES (
            S.ID,
            S.NAME,
            S.DEPARTMENT,
            S.SALARY
        )
    """

    # STEP 3: Python employee data
    employees = [
        (5, "Arjun", "IT", 75000),
        (6, "Anjali", "HR", 75000),
        (7, "Kiran", "Finance", 65000)
    ]

    # STEP 4: Execute MERGE for each employee
    for employee in employees:

        cursor.execute(sql, employee)

        print(
            "MERGE executed for:",
            employee[1]
        )

    # STEP 5: Commit transaction
    conn.commit()

    print("\nAll employee records processed successfully!")

    # STEP 6: Fetch employee records
    cursor.execute("""
        SELECT *
        FROM EMPLOYEE_SOURCE
        ORDER BY ID
    """)

    records = cursor.fetchall()

    print("\nEmployee Details")
    print("-" * 60)

    for record in records:
        print(record)

    print("\nTotal records:", len(records))

except Exception as e:

    conn.rollback()
    print("Error:", e)

finally:

    cursor.close()
    conn.close()

    print("\nSnowflake connection closed.") 
