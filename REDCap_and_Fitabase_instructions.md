# REDCap and Fitabase Instructions:

Instructions for downloading data from REDCap and Fitabase. 

## REDCap:

**Data Needed:**
- Basically everything

**How to export:**
For Basic Demographics:
1. Select instruments:
    - Researcher Forms
    - Initial Intake Form
    - Initial Visit PCSI
    - Visit 2 and 3 PCSI
    - PROMIS 
    - PSQI
    - Pedi-Fabs
2. Select events:
    - Initial Visit 
    - Symptom Resolution
    - 8-Week FU

For Weekly Surveys:
1. Select instruments:
    - Weekly Survey
2. Select events:
    - Initial Visit 

For Blood Data:
1. Select instruments:
    - Blood Analysis
2. Select events:
    - Blood Analysis

**Manual Cleaning:**  
1. Remove test participants
2. Remove columns that won't be used
3. For weekly_surveys:
    - remove empty rows
    - Make sure weekly_date is filled in for everyone
        - if missing, use survey timestamp date


## Fitabase:

**Data Needed:** 
1. Daily minutes spent in MVPA. 
2. Wear time 

**How to export:**
1. Use Fitabase export feature
2. Parameters for Fitabase Export:
- Set to "All Project Profiles"
- Start Date: 01/01/2019
- End Date: current day
- Options:
    - All Daily Activity (Day)
    - Wear Time
    - Merged Files

**Manual Cleaning:**  
1. Remove LEA, bike, msk, and MRI participants
2. Add ```record_id``` field:
    - Will need to manually connect record ID's for everyone. 
