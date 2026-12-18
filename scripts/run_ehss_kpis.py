
import sqlite3
from pathlib import Path

# Define project directory
project_dir = Path(__file__).resolve().parent.parent

# Define paths
database_path = (
    project_dir
    / "database"
    / "ehss_analytics.db"
)

sql_file = (
    project_dir
    / "sql"
    / "04_ehss_kpi_analysis.sql"
)

# Connect to database
connection = sqlite3.connect(database_path)

cursor = connection.cursor()

# Read SQL file
with open(sql_file, "r") as file:
    sql_script = file.read()

# Separate SQL queries
queries = [
    query.strip()
    for query in sql_script.split(";")
    if query.strip()
]

# Execute each query
for index, query in enumerate(queries, start=1):

    print(f"\n--- EHSS KPI {index} ---")

    cursor.execute(query)

    columns = [
        description[0]
        for description in cursor.description
    ]

    print(columns)

    results = cursor.fetchall()

    for row in results:
        print(row)

connection.close()

print("\nAll EHSS KPI queries executed successfully!")
