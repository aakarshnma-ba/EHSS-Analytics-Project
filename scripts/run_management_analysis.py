
import sqlite3
from pathlib import Path

project_dir = Path(__file__).resolve().parent.parent

database_path = project_dir / "database" / "ehss_analytics.db"
sql_file_path = project_dir / "sql" / "05_management_analysis.sql"

with open(sql_file_path, "r", encoding="utf-8") as file:
    sql_script = file.read()

connection = sqlite3.connect(database_path)
cursor = connection.cursor()

queries = [
    query.strip()
    for query in sql_script.split(";")
    if query.strip()
]

for number, query in enumerate(queries, start=1):
    print(f"\n{'=' * 55}")
    print(f"MANAGEMENT ANALYSIS - QUERY {number}")
    print("=" * 55)

    cursor.execute(query)

    columns = [description[0] for description in cursor.description]
    rows = cursor.fetchall()

    print(columns)

    for row in rows:
        print(row)

connection.close()

print("\nManagement analysis completed successfully!")
