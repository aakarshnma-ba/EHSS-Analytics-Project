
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
    / "ehss_safety_incidents_expanded.csv"
)

database_path = (
    project_dir
    / "database"
    / "ehss_analytics.db"
)

# 3. Define expected columns
expected_columns = [
    "Incident_ID",
    "Date",
    "Facility",
    "Department",
    "Incident_Type",
    "Severity",
    "Lost_Time_Days",
    "Near_Miss",
    "Root_Cause",
    "Status"
]

# 4. Load expanded CSV dataset
df = pd.read_csv(csv_path)

print("Expanded CSV dataset loaded successfully!")
print("Number of records:", len(df))

# 5. Validate dataset
if df.empty:
    raise ValueError("CSV dataset is empty.")

if len(df) != 1000:
    raise ValueError(f"Expected 1000 records, found {len(df)}.")

if list(df.columns) != expected_columns:
    raise ValueError("CSV columns do not match expected schema.")

if df["Incident_ID"].isnull().any():
    raise ValueError("Incident_ID contains missing values.")

if df["Incident_ID"].duplicated().any():
    raise ValueError("Duplicate Incident_ID values found.")

if df.isnull().any().any():
    raise ValueError("Dataset contains missing values.")

# 6. Validate Lost_Time_Days
df["Lost_Time_Days"] = pd.to_numeric(
    df["Lost_Time_Days"],
    errors="raise"
)

if (df["Lost_Time_Days"] < 0).any():
    raise ValueError("Negative Lost_Time_Days values found.")

# 7. Standardise Date format
df["Date"] = pd.to_datetime(
    df["Date"],
    errors="raise"
).dt.strftime("%Y-%m-%d")

# 8. Connect to SQLite database
connection = sqlite3.connect(database_path)

try:
    cursor = connection.cursor()

    # 9. Verify destination table exists
    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        AND name = 'ehss_incidents'
    """)

    if cursor.fetchone() is None:
        raise ValueError("ehss_incidents table does not exist.")

    # 10. Start controlled database refresh
    cursor.execute("DELETE FROM ehss_incidents")

    # 11. Insert expanded dataset
    df.to_sql(
        "ehss_incidents",
        connection,
        if_exists="append",
        index=False
    )

    # 12. Verify SQL record count
    cursor.execute(
        "SELECT COUNT(*) FROM ehss_incidents"
    )

    sql_count = cursor.fetchone()[0]

    print("\nData loading completed!")
    print("CSV records:", len(df))
    print("SQL records:", sql_count)

    if sql_count != 1000:
        raise ValueError("SQL record count mismatch!")

    # 13. Verify unique Incident IDs in SQL
    cursor.execute("""
        SELECT COUNT(DISTINCT Incident_ID)
        FROM ehss_incidents
    """)

    unique_count = cursor.fetchone()[0]

    if unique_count != sql_count:
        raise ValueError("Duplicate Incident IDs detected in SQL.")

    connection.commit()

    print("\nSUCCESS: All 1000 records loaded and verified!")
    print("Unique Incident IDs:", unique_count)

except Exception:
    connection.rollback()
    raise

finally:
    connection.close()

print("\nDatabase connection closed.")
