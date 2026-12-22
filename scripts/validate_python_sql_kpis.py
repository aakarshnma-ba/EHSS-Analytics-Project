
import sqlite3
import math
import pandas as pd

from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP


# ==================================================
# 1. PROJECT PATHS AND CONFIGURATION
# ==================================================

project_dir = Path(__file__).resolve().parent.parent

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

EXPECTED_RECORDS = 1000
DECIMAL_PLACES = Decimal("0.01")


# ==================================================
# 2. COMMON ROUNDING FUNCTION
# ==================================================

def standard_round(value):
    """
    Apply consistent rounding using ROUND_HALF_UP,
    matching SQLite ROUND() for positive midpoint values.
    """
    return float(
        Decimal(str(value)).quantize(
            DECIMAL_PLACES,
            rounding=ROUND_HALF_UP
        )
    )


# ==================================================
# 3. LOAD AND VALIDATE PYTHON DATA
# ==================================================

print("\n--- LOADING PYTHON DATA ---")

df = pd.read_csv(csv_path)

if len(df) != EXPECTED_RECORDS:
    raise ValueError(
        f"Expected {EXPECTED_RECORDS} records, "
        f"but found {len(df)}."
    )

if df["Incident_ID"].isnull().any():
    raise ValueError("Missing Incident IDs found.")

if df["Incident_ID"].duplicated().any():
    raise ValueError("Duplicate Incident IDs found.")

df["Lost_Time_Days"] = pd.to_numeric(
    df["Lost_Time_Days"],
    errors="raise"
)

if df["Lost_Time_Days"].isnull().any():
    raise ValueError("Missing Lost Time Days found.")

print(f"CSV records validated: {len(df)}")
print("Duplicate Incident IDs: None")
print("Missing Lost Time Days: None")


# ==================================================
# 4. CALCULATE PYTHON KPIs
# ==================================================

total_incidents = len(df)

closed_incidents = (
    df["Status"] == "Closed"
).sum()

total_lost_time = df["Lost_Time_Days"].sum()

average_lost_time = (
    Decimal(str(total_lost_time))
    / Decimal(str(total_incidents))
)

python_kpis = {

    "Total_Incidents":
        total_incidents,

    "High_Severity_Incidents":
        (df["Severity"] == "High").sum(),

    "Open_Incidents":
        (df["Status"] == "Open").sum(),

    "Closed_Incidents":
        closed_incidents,

    "Total_Lost_Time_Days":
        total_lost_time,

    "Total_Near_Misses":
        (df["Near_Miss"] == "Yes").sum(),

    "Closure_Rate_Percentage":
        standard_round(
            closed_incidents / total_incidents * 100
        ),

    "Average_Lost_Time_Days":
        standard_round(average_lost_time)

}


# ==================================================
# 5. CALCULATE SQL KPIs
# ==================================================

sql_query = """

SELECT

    COUNT(*) AS Total_Incidents,

    SUM(
        CASE WHEN Severity = 'High'
        THEN 1 ELSE 0 END
    ) AS High_Severity_Incidents,

    SUM(
        CASE WHEN Status = 'Open'
        THEN 1 ELSE 0 END
    ) AS Open_Incidents,

    SUM(
        CASE WHEN Status = 'Closed'
        THEN 1 ELSE 0 END
    ) AS Closed_Incidents,

    SUM(Lost_Time_Days)
        AS Total_Lost_Time_Days,

    SUM(
        CASE WHEN Near_Miss = 'Yes'
        THEN 1 ELSE 0 END
    ) AS Total_Near_Misses,

    ROUND(
        100.0 *
        SUM(
            CASE WHEN Status = 'Closed'
            THEN 1 ELSE 0 END
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS Closure_Rate_Percentage,

    ROUND(
        AVG(Lost_Time_Days),
        2
    ) AS Average_Lost_Time_Days

FROM ehss_incidents;

"""

with sqlite3.connect(database_path) as connection:

    sql_df = pd.read_sql_query(
        sql_query,
        connection
    )


# ==================================================
# 6. COMPARE PYTHON AND SQL KPIs
# ==================================================

print("\n--- PYTHON vs SQL KPI VALIDATION ---")

all_matched = True

decimal_kpis = {
    "Closure_Rate_Percentage",
    "Average_Lost_Time_Days"
}

for column in sql_df.columns:

    python_value = python_kpis[column]

    sql_value = sql_df.iloc[0][column]

    if pd.isna(sql_value):
        matched = False

    elif column in decimal_kpis:

        python_value = standard_round(python_value)
        sql_value = standard_round(sql_value)

        matched = math.isclose(
            python_value,
            sql_value,
            rel_tol=0,
            abs_tol=1e-9
        )

    else:

        matched = (
            python_value == sql_value
        )

    if not matched:
        all_matched = False

    print(
        f"{column}: "
        f"Python={python_value}, "
        f"SQL={sql_value}, "
        f"Match={matched}"
    )


# ==================================================
# 7. ADDITIONAL DATASET DIAGNOSTICS
# ==================================================

print("\n--- DATASET DIAGNOSTICS ---")

python_total = df["Lost_Time_Days"].sum()

sql_total = sql_df.iloc[0][
    "Total_Lost_Time_Days"
]

python_average = (
    df["Lost_Time_Days"].mean()
)

print("Python Total Lost Time Days:", python_total)

print("SQL Total Lost Time Days:", sql_total)

print("Python Raw Average:", python_average)

print(
    "Python Rounded Average:",
    standard_round(python_average)
)

print(
    "SQL Rounded Average:",
    sql_df.iloc[0]["Average_Lost_Time_Days"]
)


# ==================================================
# 8. FINAL VALIDATION RESULT
# ==================================================

print("\n========================================")
print("FINAL VALIDATION RESULT")
print("========================================")

if all_matched:

    print(
        "SUCCESS: All Python and SQL KPIs match!"
    )

else:

    print(
        "WARNING: Some KPI values do not match."
    )

    raise SystemExit(1)
