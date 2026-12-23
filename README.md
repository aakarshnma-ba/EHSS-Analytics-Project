# EHSS Analytics Project – Workplace Safety Analysis

## 1. Project Overview

The Environmental Health and Safety (EHSS) Analytics Project is an end-to-end data analytics project focused on analysing workplace safety incidents across multiple facilities.

The project uses Python, SQL and data visualisation techniques to identify incident patterns, evaluate safety performance, develop KPIs and generate actionable business recommendations.

The primary objective is to transform raw EHSS incident data into meaningful insights that support management decision-making and improve workplace safety.

## 2. Business Objectives

- Analyse workplace safety incidents across multiple facilities.
- Identify high-risk departments and locations.
- Evaluate incident severity and lost-time days.
- Identify recurring incident causes and risk patterns.
- Monitor monthly incident trends.
- Develop EHSS performance indicators.
- Recommend corrective and preventive actions.
- Support management with data-driven safety decisions.

## 3. Tools and Technologies

| Technology | Purpose |
|---|---|
| Python | Data cleaning, analysis and automation |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| SQL | Data querying and aggregation |
| Matplotlib / Seaborn | Data visualisation, where used |
| Jupyter Notebook | Exploratory analysis |
| VS Code | Development environment |
| Git and GitHub | Version control and project hosting |

## 4. Project Workflow

The project follows an end-to-end data analytics lifecycle.

1. Project planning and business understanding.
2. Data exploration and understanding.
3. Data cleaning and preprocessing.
4. Exploratory Data Analysis (EDA).
5. SQL-based data analysis.
6. Data visualisation.
7. Data quality assessment.
8. Advanced EHSS analysis and KPI development.
9. Management-level analysis.
10. Business insights and risk identification.
11. Management reporting and business recommendations.
12. Portfolio documentation and GitHub publication.


## 5. Dataset Description

The EHSS Analytics Project uses a structured workplace safety incident dataset representing safety events across multiple facilities and departments.

The dataset supports the analysis of incident frequency, severity, root causes, lost-time impact and incident closure status.

### Dataset Overview

| Attribute | Description |
|---|---|
| Domain | Environmental Health and Safety (EHSS) |
| Data Type | Structured incident records |
| Reporting Period | Five-month reporting period |
| Number of Incidents | 15 |
| Facilities Covered | Singapore, Thailand, Malaysia, India and Vietnam |
| Analysis Level | Facility, Department, Severity, Root Cause and Monthly Trends |

### Key Data Attributes

The analysis considers the following business dimensions:

- **Facility:** Location where the incident occurred.
- **Department:** Business function associated with the incident.
- **Incident Date:** Date on which the incident was recorded.
- **Severity:** Classification of incident severity.
- **Root Cause:** Identified or recorded cause of the incident.
- **Lost-Time Days:** Number of working days lost due to an incident.
- **Incident Status:** Whether an incident is open or closed.
- **Near Miss:** Safety event recorded without an actual injury or loss.

The dataset is used to demonstrate how structured safety information can be transformed into meaningful operational and management insights.

## 6. Data Cleaning and Quality Assessment

Data quality is an important component of the EHSS analytics lifecycle. Before performing exploratory analysis and KPI calculations, the dataset was assessed to improve consistency, reliability and analytical accuracy.

The following data quality activities were included:

### Data Quality Activities

1. **Missing Value Assessment:** Identifying missing or incomplete values in relevant fields.
2. **Duplicate Record Validation:** Checking for duplicate incident records.
3. **Data Type Validation:** Ensuring date, numerical and categorical fields use appropriate data types.
4. **Data Standardisation:** Reviewing categorical values such as facility, department, severity and incident status for consistency.
5. **Data Validation:** Checking numerical values and business attributes for logical consistency.
6. **Data Quality Assessment:** Evaluating the dataset's suitability for reporting, analysis and KPI development.

### Expected Outcome

These activities establish a more consistent dataset for incident analysis, management reporting and safety performance monitoring.

## 7. KPI Calculation Methodology

Key Performance Indicators (KPIs) were developed to evaluate workplace safety performance and provide management with measurable indicators.

The following calculation methodologies were used:

| KPI | Calculation Method |
|---|---|
| Total Incidents | Count of incident records |
| Total Lost-Time Days | Sum of lost-time days |
| Incident Closure Rate | (Closed Incidents / Total Incidents) × 100 |
| Average Lost-Time Days | Total Lost-Time Days / Total Incidents |
| High-Severity Incidents | Count of incidents classified as High severity |
| Moderate-Severity Incidents | Count of incidents classified as Moderate severity |
| Low-Severity Incidents | Count of incidents classified as Low severity |
| Near Misses | Count of records classified as near misses |

### KPI Interpretation

- **Incident Frequency:** Helps management understand the volume of recorded safety incidents.
- **Lost-Time Days:** Indicates the operational impact of workplace incidents.
- **Incident Closure Rate:** Measures the proportion of recorded incidents marked as closed.
- **Severity Distribution:** Helps identify the proportion of incidents across different severity classifications.
- **Near Miss Reporting:** Supports proactive identification of potential workplace hazards.

These KPIs provide a foundation for monitoring EHSS performance, identifying risk areas and supporting corrective and preventive actions.

*Note: Near misses should be treated as a separate classification or subset according to the dataset's business rules. They should not automatically be added to the total incident count.*

## 8. How to Run the Project

Follow the instructions below to set up and execute the EHSS Analytics Project locally.

### Prerequisites

Ensure the following tools are installed:

- Python 3.x
- Visual Studio Code
- Git
- Required Python libraries

### Step 1: Clone the Repository

```bash
git clone https://github.com/aakarshnma-ba/EHSS-Analytics-Project.git
```

### Step 2: Navigate to the Project Directory

```bash
cd EHSS-Analytics-Project
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment (Windows)

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install Project Dependencies

If a requirements.txt file is available in the project root:

```bash
pip install -r requirements.txt
```

### Step 6: Launch the Analytics Dashboard

If the application is developed using Streamlit, execute:

```bash
streamlit run app.py
```

The application will open in a browser, allowing users to interact with the EHSS analytics dashboard.

### Step 7: Explore the Analysis

Users can explore the available incident analysis, performance indicators, visualisations and management insights through the application.

**Note:** Ensure that the required project datasets and dependencies are available before launching the application.
## 9. Key Performance Indicators

The following KPIs were identified from the analysed dataset
containing 1,000 workplace safety incident records:

| KPI | Result |
|---|---:|
| Total Incidents | 1,000 |
| Total Lost-Time Days | 2,695 |
| High-Severity Incidents | 158 |
| Moderate-Severity Incidents | 339 |
| Low-Severity Incidents | 503 |
| Open Incidents | 228 |
| Closed Incidents | 772 |
| Incident Closure Rate | 77.2% |
| Near Misses | 110 |
| Average Lost-Time Days per Incident | 2.70 |

## 10. EHSS Dashboard – Visualisation Gallery

The project includes an interactive EHSS dashboard developed using Python and Streamlit. The dashboard provides management with a consolidated view of workplace safety performance across facilities and departments.

Users can explore incident patterns, severity distribution, root causes and monthly trends through interactive visualisations and dashboard filters.

### 10.1 Dashboard Overview

The main dashboard provides a consolidated view of EHSS performance indicators, including total incidents, high-severity incidents, open incidents, lost-time days and near misses.

![EHSS Dashboard Overview](reports/screenshots/01_dashboard_overview.png)

### 10.2 Facility-Level Analysis

Provides a comparative view of workplace safety incidents and lost-time impact across different facilities.

![Facility Analysis](reports/screenshots/02_facility_analysis.png)

### 10.3 Department-Level Analysis

Highlights incident distribution and lost-time impact across departments, helping management identify operational areas requiring additional safety attention.

![Department Analysis](reports/screenshots/03_department_analysis.png)

### 10.4 Root Cause Analysis

Provides visibility into recurring incident causes and their contribution to workplace safety risks.

![Root Cause Analysis](reports/screenshots/04_root_cause_analysis.png)

### 10.5 Monthly Incident Trends

Enables management to monitor incident frequency and lost-time impact over the reporting period.

![Monthly Trends](reports/screenshots/05_monthly_trends.png)

### Dashboard Business Value

The interactive dashboard helps management:

- Monitor workplace safety performance.
- Identify high-risk facilities and departments.
- Understand recurring incident causes.
- Track monthly safety trends.
- Prioritise corrective and preventive actions.
- Support evidence-based EHSS decision-making.

## 11. Key Business Insights

### Facility-Level Insights
- Singapore recorded the highest incident count.
- India recorded the highest lost-time days.
- Thailand also demonstrated a significant lost-time impact.

### Department-Level Insights
- Production recorded the highest number of incidents.
- Maintenance recorded the highest lost-time days.
- Maintenance requires further investigation into equipment-related hazards.

### Root Cause Insights
- Wet Floor was the most frequently recorded root cause.
- Unsafe Equipment contributed to 11 lost-time days.
- Chemical Handling contributed to 9 lost-time days.
- Electrical Fault contributed to 6 lost-time days.

### Monthly Trends
- Incident frequency remained consistent across the five-month reporting period.
- February recorded the highest lost-time impact.
- March recorded the lowest lost-time impact.

## 12. Business Recommendations

The analysis resulted in the following recommendations:

1. Strengthen preventive equipment maintenance.
2. Improve chemical handling procedures and employee training.
3. Introduce regular housekeeping and workplace inspections.
4. Prioritise high-risk departments.
5. Improve incident reporting and root cause documentation.
6. Strengthen corrective and preventive action tracking.
7. Introduce regular EHSS management performance reviews.

## 13. Project Structure

```text
EHSS_Analytics_Project/
│
├── data/
│
├── notebooks/
│
├── scripts/
│
├── sql/
│
reports/
├── architecture_validation_report.md
├── ehss_business_recommendations.md
├── ehss_management_report.md
├── ehss_project_architecture.md
└── python_sql_validation.txt
│
├── app.py
│
└── README.md
```

## 14. Business Value

This project demonstrates how data analytics can support EHSS management by:

- Improving visibility into workplace safety performance.
- Identifying recurring safety risks.
- Supporting evidence-based management decisions.
- Improving incident monitoring and reporting.
- Helping prioritise preventive safety interventions.
- Establishing a foundation for continuous safety improvement.

## 15. Skills Demonstrated

- Python programming
- SQL querying and data analysis
- Data cleaning and preprocessing
- Exploratory Data Analysis
- Data visualisation
- KPI development
- Root Cause Analysis
- Business Intelligence
- Management Reporting
- Business Recommendations
- Analytical Problem Solving

## 16. Project Outcome

The project demonstrates an end-to-end approach to transforming workplace safety data into actionable business insights.

It combines technical analytics skills with business understanding to support operational efficiency, risk management and workplace safety improvement.

---

**Project Category:** Data Analytics / Business Intelligence

**Domain:** Environmental Health and Safety (EHSS)

Project Status: Development, analytics, dashboard,
documentation and GitHub publication completed.

Final Portfolio Review: In progress.