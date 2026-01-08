# Methods for Processing Data

## Demographics:

1. Search each column for outliers or incorrect datapoints. 
- Columns to consider:
    - age_visit 
    - pcsi_total_current
    - pcsi_total_current_fu for visits 2 and 3
2. Convert from long to wide.
- Need to get the follow-up visit data in wide form
3. Weekly surveys:
- Combine feelings and why not columns
- Input weekly_date if missing - just add 7-days to last survey
- convert from long to wide
4. Combine datasets based on ```record_id```:
    - demographics
    - blood_assay
    - weekly_surveys

## Fitbit Data:

1. Limit to just time between visit 1 and symptom resolution. 
2. Define compliance:
- >600 min. wear time for 4+ days per week
    - Need probably 7-10 days of monitoring minimum
    - Either force 10 days of valid data or 10-day minimum monitoring period
- Could probably go as low as 8hrs/day for 3+ days if needed
3. Consider standardizing by wear time
- Probably not entirely necessary, unless compliance is really poor

## Final data 
- Combine demographics and Fitbit data together 

## Split out by aim
- Cut full dataset down by aim. 
- Print out a complete table 1. 
    - Print out table 1's for each sub-dataset and for each aim. 