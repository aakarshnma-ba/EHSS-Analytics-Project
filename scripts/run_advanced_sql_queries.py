
import sqlite3
from pathlib import Path

# Project directory
project_dir = Path(__file__).resolve().parent.parent

# Database path
database_path = (
    project_dir
    / "database"
    / "ehss_analytics.db"
)

# SQL file path
sql_file = (
    project_dir
    / "sql"
    / "03_advanced_ehss_queries.sql"
)

# Connect to database
connection = sqlite3.connect(database_path)

cursor = connection.cursor()

# Read SQL file
with open(sql_file, "r") as file:
    sql_script = file.read()

# Separate individual queries
queries = [
    query.strip()
    for query in sql_script.split(";")
    if query.strip()
]

# Execute queries
for index, query in enumerate(queries, start=1):

    print(f"\n{'=' * 50}")
    print(f"ADVANCED SQL QUERY {index}")
    print("=" * 50)

    cursor.execute(query)

    columns = [
        description[0]
        for description in cursor.description
    ]

    print(columns)

    results = cursor.fetchall()

    for row in results:
        print(row)

    print("Total rows returned:", len(results))

connection.close()

print("\nAll advanced SQL queries executed successfully!")
