
import pandas as pd
import sqlite3
from pathlib import Path

# 1. Identify project directory
project_dir = Path(__file__).resolve().parent.parent

# 2. Define file paths
csv_path = (
    project_dir
    / "data"
    / "processed"
    / "ehss_safety_incidents_cleaned.csv"
)

database_path = (
    project_dir
    / "database"
    / "ehss_analytics.db"
)

# 3. Load cleaned CSV dataset
df = pd.read_csv(csv_path)

print("CSV dataset loaded successfully!")
print("Number of records:", len(df))

# 4. Validate primary key
if df["Incident_ID"].isnull().any():
    raise ValueError("Incident_ID contains missing values.")

if df["Incident_ID"].duplicated().any():
    raise ValueError("Duplicate Incident_ID values found.")

if df.empty:
    raise ValueError("The CSV dataset is empty.")

# 5. Standardise Date format
df["Date"] = pd.to_datetime(
    df["Date"],
    errors="raise"
).dt.strftime("%Y-%m-%d")

# 6. Connect to SQLite database
connection = sqlite3.connect(database_path)

try:
    # 7. Check that the destination table exists
    cursor = connection.cursor()

    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        AND name = 'ehss_incidents'
    """)

    if cursor.fetchone() is None:
        raise ValueError("ehss_incidents table does not exist.")

    # 8. Clear existing records to prevent duplicates
    cursor.execute("DELETE FROM ehss_incidents")

    # 9. Insert cleaned records into SQL table
    df.to_sql(
        "ehss_incidents",
        connection,
        if_exists="append",
        index=False
    )

    # 10. Verify inserted records
    cursor.execute(
        "SELECT COUNT(*) FROM ehss_incidents"
    )

    sql_count = cursor.fetchone()[0]

    print("\nData loaded successfully!")
    print("CSV records:", len(df))
    print("SQL records:", sql_count)

    if sql_count != len(df):
        raise ValueError("Record count mismatch!")

    print("CSV and SQL record counts match!")

except Exception:
    connection.rollback()
    raise

finally:
    connection.close()

print("\nDatabase connection closed.")
