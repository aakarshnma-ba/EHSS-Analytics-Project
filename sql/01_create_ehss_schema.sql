
-- EHSS Analytics Database Schema

CREATE TABLE IF NOT EXISTS ehss_incidents (

    Incident_ID TEXT PRIMARY KEY,

    Date DATE NOT NULL,

    Facility TEXT NOT NULL,

    Department TEXT NOT NULL,

    Incident_Type TEXT NOT NULL,

    Severity TEXT NOT NULL,

    Lost_Time_Days INTEGER NOT NULL,

    Near_Miss TEXT NOT NULL,

    Root_Cause TEXT NOT NULL,

    Status TEXT NOT NULL

);
