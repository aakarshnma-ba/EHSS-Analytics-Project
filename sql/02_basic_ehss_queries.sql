SELECT *
FROM ehss_incidents;

SELECT
    Incident_ID,
    Date,
    Facility,
    Severity,
    Status
FROM ehss_incidents;

SELECT *
FROM ehss_incidents
WHERE Severity = 'High';

SELECT
    Incident_ID,
    Facility,
    Department,
    Severity,
    Status
FROM ehss_incidents
WHERE Status = 'Open';

SELECT
    Incident_ID,
    Date,
    Facility,
    Severity
FROM ehss_incidents
ORDER BY Date DESC;

SELECT
    Facility,
    COUNT(*) AS Total_Incidents
FROM ehss_incidents
GROUP BY Facility
ORDER BY Total_Incidents DESC;

SELECT
    Facility,
    SUM(Lost_Time_Days) AS Total_Lost_Time_Days
FROM ehss_incidents
GROUP BY Facility
ORDER BY Total_Lost_Time_Days DESC;

SELECT
    Near_Miss,
    COUNT(*) AS Total_Records
FROM ehss_incidents
GROUP BY Near_Miss;

