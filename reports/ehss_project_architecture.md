# EHSS Analytics Project – Technical Architecture

## 1. Architecture Overview

The EHSS Analytics Project follows an end-to-end data analytics approach to transform workplace safety incident records into actionable business insights.

The solution combines Python-based data processing, SQL-based analytical queries, KPI development and interactive dashboard visualisation.

## 2. Architecture Components

### 2.1 Data Source

The project uses structured EHSS incident records covering multiple facilities and departments.

The dataset contains information relating to incident dates, severity, root causes, lost-time days and incident status.

### 2.2 Data Processing – Python

Python is used for data exploration, cleaning, preprocessing and analytical operations.

Key libraries include:

- Pandas
- NumPy
- Matplotlib
- Seaborn, where applicable

### 2.3 Analytical Layer – SQL

SQL is used to perform structured data analysis and management-level queries.

Analytical activities include:

- Facility-level incident aggregation.
- Department-level incident analysis.
- Lost-time day calculations.
- Root cause analysis.
- Management reporting queries.

### 2.4 KPI Development

The analytical layer supports the development of EHSS performance indicators, including:

- Total Incidents.
- High-Severity Incidents.
- Open and Closed Incidents.
- Total Lost-Time Days.
- Near Misses.
- Incident Closure Rate.

### 2.5 Dashboard and Visualisation

Streamlit provides an interactive interface for exploring EHSS performance.

The dashboard includes facility and department filters, KPI indicators, incident analysis and visual representations of safety trends.

### 2.6 Management Reporting

The final analytical outputs support management understanding of:

- High-risk facilities.
- Department-level safety concerns.
- Recurring root causes.
- Lost-time impact.
- Opportunities for corrective and preventive actions.

## 3. Technology Stack

| Component | Technology |
|---|---|
| Programming | Python |
| Data Processing | Pandas, NumPy |
| Database Analysis | SQL |
| Visualisation | Matplotlib, Seaborn, Streamlit |
| Development | VS Code, Jupyter Notebook |
| Version Control | Git and GitHub |

## 4. Expected Business Outcome

The architecture demonstrates how workplace safety information can be processed, analysed and presented through an interactive analytics solution.

It provides a foundation for improved safety monitoring, risk identification, management reporting and data-driven decision-making.