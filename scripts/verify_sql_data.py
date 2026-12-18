
import sqlite3
from pathlib import Path

project_dir = Path(__file__).resolve().parent.parent

database_path = (
    project_dir
    / "database"
    / "ehss_analytics.db"
)

connection = sqlite3.connect(database_path)

cursor = connection.cursor()

# Retrieve first five records
cursor.execute("""
    SELECT *
    FROM ehss_incidents
    LIMIT 5
""")

records = cursor.fetchall()

print("--- First Five EHSS Records ---")

for record in records:
    print(record)

# Retrieve total records
cursor.execute("""
    SELECT COUNT(*)
    FROM ehss_incidents
""")

print("\nTotal SQL Records:", cursor.fetchone()[0])

connection.close()
