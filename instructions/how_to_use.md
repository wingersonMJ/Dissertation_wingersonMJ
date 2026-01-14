# Instructions for downloading data:

Instructions for downloading data from REDCap and Fitabase.  

## REDCap:

**Data needed:**  
- Nearly everything in the MEDIC project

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

**Data needed:**  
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

## Flow of code:

***Utils* folder:**  
1. blood_processing.py
    - Contains function for log-transform, windsorize, and other adjustments 
    for the blood data from REDCAP. 
2. demographics_processing.py
    - Contains functions for converting the demographics data from REDCAP to 
    wide format. Originally it will be in long format. 
3. fitbit_processing.py
    - These are the essential functions for processing fitbit data. There are 
    several.
    - ```minimum_wear_time``` is a function for setting the minumum ammount of 
    "wear time" for a day to be valid. It requires the activity data and a 
    dataset from fitabase of device wear times. 
        - standard is >= 600 minutes for a day to be considered valid. 
    - ```renaming``` is a function for adjusting the record_id for subjects 
    when that record_id is incorrect in fitabase (i.e., does not match the 
    ID in REDCAP).
    - ```set_monitoring_period``` is a function for defining the minimum and 
    maximum monitoring period for activity data. 
        - A typical minimum is 10 days. This would include activity data for 
        a minimum of 10-days for all subjects who have activity data. 
        - A typical maximum might be 28-days. This would cap the top end of 
        the monitoring period to 28-days after the subjects Visit 1 date. 
        - Each subject's 'sx_resolution_date' is used to cap the monitoring 
        period as well. However, this date is overriden if not >= your defined 
        minimum montoring days. 
    - ```compliance``` a function for defining a compliance threshold.
        - Out of all the days included in a subject's monitoring period, 
        how many have valid data? 
        - A typical threshold is 3-days per week, or ~43%. 
        - This function will find all subjects who have at least 43% valid days 
        in their monitoring period and will keep them in the dataset. It will 
        filter out those who do not meet the compliance threshold. 
    - ```wide_activity``` converts to wide format. 
4. weekly_processing.py
    - keeps only weekly surveys that were completed within 7-days (i.e., one 
    week) of the subjects symptom resolution date. 
    - Converts that data to wide format as well and generates some 
    means/averages across all the subject surveys. 
5. data_processing_steps.py
    - It all comes together here...
    - ```blood_preprocessing``` combines a bunch of functions for finally 
    processing all of the blood data. Also provides some neat figures. 
    - ```fitbit_demog_weekly``` combines all of the above fitbit, demographic, 
    and weekly survey functions to process that data at once. 
    - ```combine``` combines all the data into one dataset. 

## processing_applied.py

**processing_applied.py** is the only file you actually need to run!!!  

This runs all the above functions. You can adjust parameters for 
the method of processing blood, the minimum wear time required for valid 
activity data, the length of the monitoring period, and the threshold for 
determing fitbit compliance.  
