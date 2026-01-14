import pandas as pd
import numpy as np

### define minimum wear time
def minimum_wear_time(
    activity_df,
    wear_df,
    threshold=600
    ):
    """
    Sets the minimum wear time threshold and adds nan for days below thresh.
    
    :param activity_df: Pandas df of activity data
    :param wear_df: Pandas df of wear time data
    :param threshold: Threshold to use! Default is 600 minutes.
    :return: Activity df with values removed based on weartime threshold.
    """
    temp_df = activity_df.copy()

    # generate mvpa variable
    temp_df['mvpa'] = temp_df['VeryActiveMinutes'] + (
        temp_df['FairlyActiveMinutes'])

    # align day column name
    wear_df = wear_df.rename(columns={'Day': 'ActivityDate'})

    # create bool to later use for data removal
    wear_df['bool'] = wear_df['TotalMinutesWearTime'] >= threshold

    # merge weartime and activity datasets
    temp_df = temp_df.merge(
        wear_df[['record_id', 'ActivityDate', 'bool']],
        on=['record_id', 'ActivityDate'],
        how='left'
    )

    # replace with nan if bool == false
    cols_to_nan = temp_df.loc[:, 'TotalSteps':'bool'].columns[:-1]
    temp_df.loc[~temp_df['bool'], cols_to_nan] = np.nan

    return temp_df

### renaming
def renaming(
    activity_df,
    wear_df,
    demog_df,
    id_mapping,
    record_id='record_id',
    verbose=True
    ):
    """
    Renames some of the record_id's that are not consistent across files.
    
    :param activity_df: Pandas df of activity data.
    :param wear_df: Pandas df of wear time data.
    :param demog_df: Pandas df of demographic data.
    :param id_mapping: A dict of incorrect -> correct record_id's
    :param record_id: The variable name for the record id.
    :param verbose: If you want it to print confirmation that it worked.
    :return: Pandas df's for all three df inputs above.
    """
    # set to all lowercase
    activity_df[record_id] = activity_df[record_id].str.lower()
    wear_df[record_id] = wear_df[record_id].str.lower()
    demog_df[record_id] = demog_df[record_id].str.lower()

    # use id map
    activity_df[record_id] = activity_df[record_id].replace(id_mapping)
    wear_df[record_id] = wear_df[record_id].replace(id_mapping)

    # check that it worked
    if verbose:
        activ_ids = set(activity_df['record_id'].unique())
        demog_ids = set(demog_df['record_id'].unique())

        only_in_activ = activ_ids - demog_ids
        only_in_demog = demog_ids - activ_ids
        in_both = activ_ids & demog_ids

        print(f"IDs only in activ: {len(only_in_activ)}")
        print(f"IDs only in demog: {len(only_in_demog)}")
        print(f"IDs in both: {len(in_both)}")

        print("\nIDs only in activ:")
        print(sorted(only_in_activ))

        print("\nIDs only in demog:")
        print(sorted(only_in_demog))

    return activity_df, wear_df, demog_df 

### monitoring period function
def set_monitoring_period(
    activity_df,
    demog_df,
    min_days=10,
    max_days=28
    ):
    """
    Set the monitoring period to only keep days in that period of time.
    
    :param activity_df: Pandas df of activity data
    :param demog_df: Pandas df of demog data
    :param min_days: Minimum number of days of monitoring.
    :param max_days: Max days of monitoring.
    :return: A df of activity data filter to the monitoring period
    """
    # merge activity data with sx_resolution_date
    activity_df = activity_df.merge(
        demog_df[['record_id', 'sx_resolution_date', 'v1_date']],
        on='record_id',
        how='left'
    )

    # convert date columns to datetime
    activity_df['ActivityDate'] = pd.to_datetime(activity_df['ActivityDate'])
    activity_df['sx_resolution_date'] = pd.to_datetime(activity_df['sx_resolution_date'])
    activity_df['v1_date'] = pd.to_datetime(activity_df['v1_date'])

    # sort by activity date 
    activity_df = activity_df.sort_values(['record_id', 'ActivityDate'])

    # calc monitoring period boundaries
    activity_df['min_monitoring_end_date'] = (
        activity_df['v1_date'] + pd.Timedelta(days=min_days)
    )
    activity_df['max_monitoring_end_date'] = (
        activity_df['v1_date'] + pd.Timedelta(days=max_days)
    )

    # get actual end date
    activity_df['actual_monitoring_end_date'] = (
        activity_df[
            ['min_monitoring_end_date', 'sx_resolution_date']
        ].max(axis=1)
    )
    activity_df['actual_monitoring_end_date'] = (
        activity_df[
            ['actual_monitoring_end_date', 'max_monitoring_end_date']
        ].min(axis=1)
    )

    # make a mask for activity days
    activity_df['mask'] = (
        (activity_df['ActivityDate'] >= activity_df['v1_date']) & 
        (activity_df['ActivityDate'] <= activity_df['actual_monitoring_end_date'])
    )

    # filter days down
    activity_df = activity_df[activity_df['mask']].copy()

    return activity_df

### compliance functions
def compliance(activity_df, days_threshold=3):
    """
    Define compliance threshold and filter data as such.
    
    :param activity_df: Activity data.
    :param days_threshold: Days per week of compliance that are required.
    :return: A df of activity data with only compliant subjects included.
    """
    threshold_proportion  = np.round((days_threshold/7), 6)

    compliant = activity_df.groupby('record_id')['bool'].mean()
    compliant_subjects = compliant[compliant >= threshold_proportion].index
    subjects_to_keep = activity_df[activity_df['record_id'].isin(compliant_subjects)]

    return subjects_to_keep

### convert to wide and add mean
def wide_activity(
    activity_df,
    vars_to_mean
    ):
    """
    Convert to wide and add mean columns for the entire monitoring period.
    
    :param activity_df: Activity data.
    :param vars_to_mean: A list of variables to generate means for. 
    :return: A Pandas df in wide format with the added mean columns.
    """
    activity_df['day_num'] = (activity_df['ActivityDate'] - 
                              activity_df['v1_date']).dt.days + 1

    wide_df = activity_df.pivot(
        index='record_id',
        columns='day_num',
        values=activity_df.columns.drop(
            ['record_id', 'day_num', 'v1_date', 'sx_resolution_date',
             'min_monitoring_end_date', 'max_monitoring_end_date'
             ]).tolist()
    )

    # fix naming
    wide_df.columns = [f"{col}_day{day}" for col, day in wide_df.columns]
    wide_df = wide_df.reset_index()

    # add mean columns
    for var in vars_to_mean:
        cols = [col for col in wide_df.columns if col.startswith(f"{var}_day")]
        wide_df[f"{var}_mean"] = wide_df[cols].mean(axis=1)

    return wide_df
