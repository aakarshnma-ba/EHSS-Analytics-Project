
import sqlite3
from pathlib import Path

# Identify the main project directory
project_dir = Path(__file__).resolve().parent.parent

# Create database folder
database_dir = project_dir / "database"
database_dir.mkdir(parents=True, exist_ok=True)

# Define database file path
database_path = database_dir / "ehss_analytics.db"

# Establish SQLite connection
connection = sqlite3.connect(database_path)

# Verify database connection
print("SQLite database created successfully!")

print("Database location:", database_path)

# Close connection
connection.close()

print("Database connection closed.")
