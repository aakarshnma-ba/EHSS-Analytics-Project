
import sqlite3
from pathlib import Path

project_dir = Path(__file__).resolve().parent.parent

database_path = (
    project_dir
    / "database"
    / "ehss_analytics.db"
)

sql_file = (
    project_dir
    / "sql"
    / "02_basic_ehss_queries.sql"
)

connection = sqlite3.connect(database_path)

cursor = connection.cursor()

# Read SQL file
with open(sql_file, "r") as file:
    sql_script = file.read()

# Execute individual queries
queries = [
    query.strip()
    for query in sql_script.split(";")
    if query.strip()
]

for index, query in enumerate(queries, start=1):

    print(f"\n--- SQL Query {index} ---")

    cursor.execute(query)

    # Display column names
    columns = [
        description[0]
        for description in cursor.description
    ]

    print(columns)

    # Display query results
    for row in cursor.fetchall():
        print(row)

connection.close()

print("\nAll SQL queries executed successfully!")
