SELECT
    Incident_ID,
    Facility,
    Severity,

    CASE
        WHEN Severity = 'High' THEN 'Critical Attention'
        WHEN Severity = 'Moderate' THEN 'Monitor'
        WHEN Severity = 'Low' THEN 'Routine Monitoring'
        ELSE 'Review Required'
    END AS Risk_Category

FROM ehss_incidents;

SELECT
    Incident_ID,
    Facility,
    Lost_Time_Days

FROM ehss_incidents

WHERE Lost_Time_Days > (
    SELECT AVG(Lost_Time_Days)
    FROM ehss_incidents
);

WITH Department_Analysis AS (

    SELECT
        Department,
        COUNT(*) AS Total_Incidents,
        SUM(Lost_Time_Days) AS Total_Lost_Days

    FROM ehss_incidents

    GROUP BY Department

)

SELECT *
FROM Department_Analysis
ORDER BY Total_Incidents DESC;

WITH Facility_Summary AS (

    SELECT
        Facility,
        COUNT(*) AS Facility_Incident_Count

    FROM ehss_incidents

    GROUP BY Facility

)

SELECT
    e.Incident_ID,
    e.Facility,
    e.Severity,
    e.Status,
    f.Facility_Incident_Count

FROM ehss_incidents e

INNER JOIN Facility_Summary f

ON e.Facility = f.Facility

ORDER BY f.Facility_Incident_Count DESC;

SELECT
    Facility,
    Total_Incidents,

    RANK() OVER (
        ORDER BY Total_Incidents DESC
    ) AS Facility_Rank

FROM (

    SELECT
        Facility,
        COUNT(*) AS Total_Incidents

    FROM ehss_incidents

    GROUP BY Facility

) AS Facility_Data;