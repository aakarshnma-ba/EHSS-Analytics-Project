
-- 1. Incident distribution by facility
SELECT
    Facility,
    COUNT(*) AS Total_Incidents,
    SUM(Lost_Time_Days) AS Total_Lost_Time_Days
FROM ehss_incidents
GROUP BY Facility
ORDER BY Total_Incidents DESC;


-- 2. Incident distribution by department
SELECT
    Department,
    COUNT(*) AS Total_Incidents,
    SUM(Lost_Time_Days) AS Total_Lost_Time_Days
FROM ehss_incidents
GROUP BY Department
ORDER BY Total_Incidents DESC;


-- 3. Incident distribution by severity
SELECT
    Severity,
    COUNT(*) AS Incident_Count
FROM ehss_incidents
GROUP BY Severity
ORDER BY Incident_Count DESC;


-- 4. Root cause analysis
SELECT
    Root_Cause,
    COUNT(*) AS Incident_Count,
    SUM(Lost_Time_Days) AS Total_Lost_Time_Days
FROM ehss_incidents
GROUP BY Root_Cause
ORDER BY Incident_Count DESC;


-- 5. Incident trends by month
SELECT
    strftime('%Y-%m', Date) AS Incident_Month,
    COUNT(*) AS Total_Incidents,
    SUM(Lost_Time_Days) AS Total_Lost_Time_Days
FROM ehss_incidents
GROUP BY strftime('%Y-%m', Date)
ORDER BY Incident_Month;
