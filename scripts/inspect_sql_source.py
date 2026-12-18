
import pandas as pd
from pathlib import Path

# Define project directory
project_dir = Path(__file__).resolve().parent.parent

# Locate cleaned EHSS dataset
file_path = (
    project_dir
    / "data"
    / "processed"
    / "ehss_safety_incidents_cleaned.csv"
)

# Load dataset
df = pd.read_csv(file_path)

# Display dataset information
print("\n--- EHSS Dataset Overview ---")
print("Total rows:", df.shape[0])
print("Total columns:", df.shape[1])

print("\n--- Column Names ---")
print(df.columns.tolist())

print("\n--- Data Types ---")
print(df.dtypes)

print("\n--- Sample Records ---")
print(df.head())

print("\n--- Missing Values ---")
print(df.isnull().sum())
