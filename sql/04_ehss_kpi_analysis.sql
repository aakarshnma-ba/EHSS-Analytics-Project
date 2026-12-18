SELECT
    COUNT(*) AS Total_Incidents
FROM ehss_incidents;

SELECT
    COUNT(*) AS High_Severity_Incidents
FROM ehss_incidents
WHERE Severity = 'High';

SELECT
    COUNT(*) AS Open_Incidents
FROM ehss_incidents
WHERE Status = 'Open';

SELECT
    COUNT(*) AS Closed_Incidents
FROM ehss_incidents
WHERE Status = 'Closed';

SELECT
    SUM(Lost_Time_Days) AS Total_Lost_Time_Days
FROM ehss_incidents;

SELECT
    COUNT(*) AS Total_Near_Misses
FROM ehss_incidents
WHERE Near_Miss = 'Yes';

SELECT
    COUNT(*) AS Total_Incidents,

    SUM(
        CASE
            WHEN Status = 'Closed' THEN 1
            ELSE 0
        END
    ) AS Closed_Incidents,

    ROUND(
        100.0 * SUM(
            CASE
                WHEN Status = 'Closed' THEN 1
                ELSE 0
            END
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS Closure_Rate_Percentage

FROM ehss_incidents;

SELECT
    ROUND(
        AVG(Lost_Time_Days),
        2
    ) AS Average_Lost_Time_Days
FROM ehss_incidents;

SELECT

    COUNT(*) AS Total_Incidents,

    SUM(
        CASE WHEN Severity = 'High'
        THEN 1 ELSE 0 END
    ) AS High_Severity_Incidents,

    SUM(
        CASE WHEN Status = 'Open'
        THEN 1 ELSE 0 END
    ) AS Open_Incidents,

    SUM(
        CASE WHEN Status = 'Closed'
        THEN 1 ELSE 0 END
    ) AS Closed_Incidents,

    SUM(Lost_Time_Days) AS Total_Lost_Time_Days,

    SUM(
        CASE WHEN Near_Miss = 'Yes'
        THEN 1 ELSE 0 END
    ) AS Total_Near_Misses,

    ROUND(
        100.0 * SUM(
            CASE WHEN Status = 'Closed'
            THEN 1 ELSE 0 END
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS Closure_Rate_Percentage,

    ROUND(
        AVG(Lost_Time_Days),
        2
    ) AS Average_Lost_Time_Days

FROM ehss_incidents;