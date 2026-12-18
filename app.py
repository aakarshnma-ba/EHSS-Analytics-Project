from click import File
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

#Page configuration
st.set_page_config(
page_title="ABC Manufacturing - EHSS Dashboard",
page_icon="🏭",
layout="wide"
)
#Dashboard title
st.title("🏭 ABC Manufacturing Group")
st.subheader("Environment, Health, Safety & Sustainability Dashboard")

st.write(
"Interactive overview of workplace safety incidents."
)
#Load cleaned data
project_dir = Path(__file__).resolve().parent

data_file = (
    project_dir / "data" / "processed"
/ "ehss_safety_incidents_cleaned.csv"
)

df = pd.read_csv(data_file)
df["Date"] = pd.to_datetime(df["Date"])
#Sidebar filters
st.sidebar.header("Dashboard Filters")

facilities = ["All"] + sorted(df["Facility"].unique().tolist())

selected_facility = st.sidebar.selectbox(
"Select Facility",
facilities
)

departments = ["All"] + sorted(df["Department"].unique().tolist())

selected_department = st.sidebar.selectbox(
"Select Department",
departments
)
#Apply filters
filtered_df = df.copy()

if selected_facility != "All":
    filtered_df = filtered_df[
filtered_df["Facility"] == selected_facility
]

if selected_department != "All":
    filtered_df = filtered_df[
filtered_df["Department"] == selected_department
]
#Calculate KPIs
total_incidents = len(filtered_df)

high_severity = (
filtered_df["Severity"] == "High"
).sum()

open_incidents = (
filtered_df["Status"] == "Open"
).sum()

lost_time_days = filtered_df["Lost_Time_Days"].sum()

near_misses = (
filtered_df["Near_Miss"] == "Yes"
).sum()
#KPI cards
st.markdown("### EHSS Performance Indicators")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Incidents", total_incidents)
col2.metric("High Severity", high_severity)
col3.metric("Open Incidents", open_incidents)
col4.metric("Lost-Time Days", lost_time_days)
col5.metric("Near Misses", near_misses)

st.divider()
#Incident severity chart
st.markdown("### Incident Severity Distribution")

severity_data = (
filtered_df["Severity"]
.value_counts()
.reset_index()
)

severity_data.columns = ["Severity", "Count"]

fig_severity = px.pie(
severity_data,
names="Severity",
values="Count",
title="Incidents by Severity",
hole=0.4
)

st.plotly_chart(fig_severity, use_container_width=True)
#Facility incident chart
st.markdown("### Incidents by Facility")

facility_data = (
filtered_df.groupby("Facility")
.size()
.reset_index(name="Incident_Count")
)

fig_facility = px.bar(
facility_data,
x="Facility",
y="Incident_Count",
title="Facility-wise Incident Count",
text="Incident_Count"
)

st.plotly_chart(fig_facility, use_container_width=True)
#Department lost-time chart
st.markdown("### Lost-Time Days by Department")

department_data = (
filtered_df.groupby("Department")["Lost_Time_Days"]
.sum()
.reset_index()
)

fig_department = px.bar(
department_data,
x="Department",
y="Lost_Time_Days",
title="Department-wise Lost-Time Days",
text="Lost_Time_Days"
)

st.plotly_chart(fig_department, use_container_width=True)
#Incident records
st.markdown("### Incident Details")

st.dataframe(
filtered_df,
use_container_width=True,
hide_index=True
)

st.caption(
"Training project using fictional EHSS incident data."
)
