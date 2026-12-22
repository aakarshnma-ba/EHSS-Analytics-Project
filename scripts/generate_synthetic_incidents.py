
import csv
import random
from datetime import date, timedelta
from pathlib import Path

# --------------------------------------------------
# EHSS SYNTHETIC INCIDENT DATA GENERATOR
# --------------------------------------------------

random.seed(42)

PROJECT_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    PROJECT_DIR / "data/raw/ehss_safety_incidents.csv"
)

OUTPUT_FILE = (
    PROJECT_DIR / "data/processed/"
    "ehss_safety_incidents_expanded.csv"
)

REQUIRED_COLUMNS = [
    "Incident_ID",
    "Date",
    "Facility",
    "Department",
    "Incident_Type",
    "Severity",
    "Lost_Time_Days",
    "Near_Miss",
    "Root_Cause",
    "Status",
]

FACILITIES = [
    "Singapore", "India", "Malaysia",
    "Thailand", "Vietnam"
]

DEPARTMENTS = [
    "Production", "Warehouse", "Maintenance"
]

INCIDENT_TYPES = [
    "Slip",
    "Equipment Injury",
    "Electrical",
    "Manual Handling",
    "Chemical Exposure",
]

SEVERITIES = ["Low", "Moderate", "High"]

ROOT_CAUSES = {
    "Slip": ["Wet Floor"],
    "Equipment Injury": [
        "Unsafe Equipment", "Poor Maintenance"
    ],
    "Electrical": ["Electrical Fault"],
    "Manual Handling": [
        "Incorrect Lifting", "Manual Handling"
    ],
    "Chemical Exposure": ["Chemical Handling"],
}

DEPARTMENT_MAPPING = {
    "Slip": ["Production", "Warehouse"],
    "Equipment Injury": ["Maintenance", "Production"],
    "Electrical": ["Maintenance"],
    "Manual Handling": ["Production", "Warehouse"],
    "Chemical Exposure": ["Production", "Warehouse"],
}

# --------------------------------------------------
# GENERATE LOST-TIME DAYS
# --------------------------------------------------

def generate_lost_time(severity, near_miss):

    if near_miss == "Yes":
        return 0

    if severity == "Low":
        return random.randint(0, 1)

    if severity == "Moderate":
        return random.randint(1, 5)

    return random.randint(3, 15)


# --------------------------------------------------
# GENERATE SYNTHETIC RECORD
# --------------------------------------------------

def generate_incident(incident_id):

    start_date = date(2026, 1, 1)
    end_date = date(2026, 12, 31)

    random_days = random.randint(
        0, (end_date - start_date).days
    )

    incident_date = start_date + timedelta(
        days=random_days
    )

    incident_type = random.choices(
        INCIDENT_TYPES,
        weights=[28, 20, 12, 24, 16],
        k=1
    )[0]

    near_miss = (
        "Yes" if random.random() < 0.12 else "No"
    )

    if near_miss == "Yes":
        severity = "Low"
    else:
        severity = random.choices(
            SEVERITIES,
            weights=[45, 35, 20],
            k=1
        )[0]

    lost_time = generate_lost_time(
        severity, near_miss
    )

    department = random.choice(
        DEPARTMENT_MAPPING[incident_type]
    )

    root_cause = random.choice(
        ROOT_CAUSES[incident_type]
    )

    status = random.choices(
        ["Closed", "Open"],
        weights=[78, 22],
        k=1
    )[0]

    return {
        "Incident_ID": incident_id,
        "Date": incident_date.isoformat(),
        "Facility": random.choice(FACILITIES),
        "Department": department,
        "Incident_Type": incident_type,
        "Severity": severity,
        "Lost_Time_Days": str(lost_time),
        "Near_Miss": near_miss,
        "Root_Cause": root_cause,
        "Status": status,
    }


# --------------------------------------------------
# LOAD AND VALIDATE ORIGINAL DATA
# --------------------------------------------------

with open(INPUT_FILE, "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    if reader.fieldnames != REQUIRED_COLUMNS:
        raise ValueError(
            f"Unexpected columns: {reader.fieldnames}"
        )

    original_records = list(reader)

if len(original_records) != 15:
    raise ValueError(
        f"Expected 15 original records, found {len(original_records)}"
    )

existing_ids = {
    record["Incident_ID"] for record in original_records
}

if len(existing_ids) != len(original_records):
    raise ValueError("Duplicate IDs in original dataset.")

# --------------------------------------------------
# GENERATE 985 NEW RECORDS
# --------------------------------------------------

synthetic_records = []

for number in range(16, 1001):

    incident_id = f"INC{number:03d}"

    if incident_id in existing_ids:
        raise ValueError(f"Duplicate ID: {incident_id}")

    synthetic_records.append(
        generate_incident(incident_id)
    )

# --------------------------------------------------
# COMBINE AND VALIDATE
# --------------------------------------------------

combined_records = (
    original_records + synthetic_records
)

assert len(combined_records) == 1000

all_ids = [
    record["Incident_ID"]
    for record in combined_records
]

assert len(set(all_ids)) == 1000

assert combined_records[:15] == original_records

# --------------------------------------------------
# SAVE TO NEW FILE - ORIGINALS PRESERVED
# --------------------------------------------------

OUTPUT_FILE.parent.mkdir(
    parents=True, exist_ok=True
)

with open(
    OUTPUT_FILE, "w", newline="", encoding="utf-8"
) as file:

    writer = csv.DictWriter(
        file, fieldnames=REQUIRED_COLUMNS
    )

    writer.writeheader()
    writer.writerows(combined_records)

print("EHSS SYNTHETIC DATA GENERATION COMPLETE")
print("----------------------------------------")
print("Original records:", len(original_records))
print("Synthetic records:", len(synthetic_records))
print("Combined records:", len(combined_records))
print("Unique incident IDs:", len(set(all_ids)))
print("Output file:", OUTPUT_FILE.name)
print("Original records preserved: YES")
print("Random seed: 42")
