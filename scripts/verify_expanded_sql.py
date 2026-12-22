
import sqlite3
from pathlib import Path

# Identify project directory
project_dir = Path(__file__).resolve().parent.parent

# Database path
database_path = project_dir / "database" / "ehss_analytics.db"

# Connect to SQLite
connection = sqlite3.connect(database_path)
cursor = connection.cursor()

print("=" * 55)
print("EHSS EXPANDED DATASET - SQL VALIDATION")
print("=" * 55)

# 1. Total records
cursor.execute("SELECT COUNT(*) FROM ehss_incidents")
print("Total records:", cursor.fetchone()[0])

# 2. Unique Incident IDs
cursor.execute(
    "SELECT COUNT(DISTINCT Incident_ID) FROM ehss_incidents"
)
print("Unique Incident IDs:", cursor.fetchone()[0])

# 3. Missing Incident IDs
cursor.execute("""
    SELECT COUNT(*)
    FROM ehss_incidents
    WHERE Incident_ID IS NULL
""")
print("Missing Incident IDs:", cursor.fetchone()[0])

# 4. Missing Root Causes
cursor.execute("""
    SELECT COUNT(*)
    FROM ehss_incidents
    WHERE Root_Cause IS NULL
    OR TRIM(Root_Cause) = ''
""")
print("Missing Root Causes:", cursor.fetchone()[0])

# 5. Negative Lost Time
cursor.execute("""
    SELECT COUNT(*)
    FROM ehss_incidents
    WHERE Lost_Time_Days < 0
""")
print("Negative Lost Time:", cursor.fetchone()[0])

# 6. Verify INC014 correction
cursor.execute("""
    SELECT Root_Cause
    FROM ehss_incidents
    WHERE Incident_ID = 'INC014'
""")
result = cursor.fetchone()

print("INC014 Root Cause:", result[0] if result else "Not Found")

# Close connection
connection.close()

print("=" * 55)
print("SQL VALIDATION COMPLETED")
print("=" * 55)
