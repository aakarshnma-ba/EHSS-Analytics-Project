
import sqlite3
import pandas as pd
from pathlib import Path

# Project directory
project_dir = Path(__file__).resolve().parent.parent

csv_path = (
    project_dir / "data" / "processed"
    / "ehss_safety_incidents_cleaned.csv"
)

database_path = (
    project_dir / "database" / "ehss_analytics.db"
)

# Load Python dataset
df = pd.read_csv(csv_path)

# Calculate Python KPIs
python_kpis = {
    "Total_Incidents": len(df),

    "High_Severity_Incidents":
        (df["Severity"] == "High").sum(),

    "Open_Incidents":
        (df["Status"] == "Open").sum(),

    "Closed_Incidents":
        (df["Status"] == "Closed").sum(),

    "Total_Lost_Time_Days":
        df["Lost_Time_Days"].sum(),

    "Total_Near_Misses":
        (df["Near_Miss"] == "Yes").sum(),

    "Closure_Rate_Percentage":
        round(
            (df["Status"] == "Closed").sum()
            / len(df) * 100, 2
        ),

    "Average_Lost_Time_Days":
        round(df["Lost_Time_Days"].mean(), 2)
}

# Connect to SQLite
connection = sqlite3.connect(database_path)

sql_query = """
SELECT
    COUNT(*) AS Total_Incidents,
    SUM(CASE WHEN Severity = 'High'
        THEN 1 ELSE 0 END) AS High_Severity_Incidents,
    SUM(CASE WHEN Status = 'Open'
        THEN 1 ELSE 0 END) AS Open_Incidents,
    SUM(CASE WHEN Status = 'Closed'
        THEN 1 ELSE 0 END) AS Closed_Incidents,
    SUM(Lost_Time_Days) AS Total_Lost_Time_Days,
    SUM(CASE WHEN Near_Miss = 'Yes'
        THEN 1 ELSE 0 END) AS Total_Near_Misses,
    ROUND(
        100.0 * SUM(CASE WHEN Status = 'Closed'
        THEN 1 ELSE 0 END) / NULLIF(COUNT(*), 0),
        2
    ) AS Closure_Rate_Percentage,
    ROUND(AVG(Lost_Time_Days), 2)
        AS Average_Lost_Time_Days
FROM ehss_incidents;
"""

sql_df = pd.read_sql_query(sql_query, connection)

connection.close()

# Compare results
print("\n--- PYTHON vs SQL KPI VALIDATION ---")

all_matched = True

for column in sql_df.columns:

    python_value = python_kpis[column]
    sql_value = sql_df.iloc[0][column]

    matched = python_value == sql_value

    if not matched:
        all_matched = False

    print(
        f"{column}: Python={python_value}, "
        f"SQL={sql_value}, Match={matched}"
    )

print("\nFINAL VALIDATION RESULT:")

if all_matched:
    print("SUCCESS: All Python and SQL KPIs match!")
else:
    print("WARNING: Some KPI values do not match.")
