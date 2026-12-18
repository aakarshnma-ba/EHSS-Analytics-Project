
import sqlite3
from pathlib import Path

# Define project directory
project_dir = Path(__file__).resolve().parent.parent

# Define database and SQL file paths
database_path = project_dir / "database" / "ehss_analytics.db"

sql_file = project_dir / "sql" / "01_create_ehss_schema.sql"

# Connect to database
connection = sqlite3.connect(database_path)

# Read SQL file
with open(sql_file, "r") as file:
    sql_script = file.read()

# Execute SQL schema
connection.executescript(sql_script)

# Confirm table creation
cursor = connection.cursor()

cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
""")

tables = cursor.fetchall()

print("Tables created successfully:")

for table in tables:
    print(table[0])

# Close connection
connection.close()
