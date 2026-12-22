
import os
import snowflake.connector

# STEP 1: Read credentials securely
user = os.getenv("SNOWFLAKE_USER")
account = os.getenv("SNOWFLAKE_ACCOUNT")
password = os.getenv("SNOWFLAKE_PASSWORD")

conn = None
cur = None

try:
    # STEP 2: Validate credentials
    if not all([user, account, password]):
        raise ValueError("Snowflake credentials are missing.")

    # STEP 3: Connect to Snowflake
    conn = snowflake.connector.connect(
        user=user,
        account=account,
        password=password,
        role="ACCOUNTADMIN",
        warehouse="STREAM_PRACTICE_WH",
        database="STREAMS_PRACTICE_DB",
        schema="PUBLIC"  
    )   

    print("Connected to Snowflake successfully!")

    # STEP 4: Create cursor
    cur = conn.cursor()

    # STEP 5: Fetch employee records
    query = """
        SELECT EMP_ID, EMP_NAME, DEPARTMENT, SALARY
        FROM EMPLOYEE_PYTHON
        ORDER BY EMP_ID
    """

    cur.execute(query)
    rows = cur.fetchall()

    # STEP 6: Display records
    print("\nEmployee Details")
    print("-" * 65)

    for row in rows:
        emp_id, name, department, salary = row

        print(
            f"ID: {emp_id} | "
            f"Name: {name} | "
            f"Department: {department} | "
            f"Salary: {salary}"
        )

    print("-" * 65)
    print("Total records fetched:", len(rows))

except Exception as e:
    print("Error:", e)

finally:
    if cur is not None:
        cur.close()

    if conn is not None:
        conn.close()

    print("\nSnowflake connection closed.")


