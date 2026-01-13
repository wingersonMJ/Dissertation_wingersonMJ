import pandas as pd
import numpy as np

from utils.plots.exploration import mj_hist

### Overall function for processing weekly survey data
def weekly_processing(
    data,
    demog_df,
    vars_to_mean,
    save,
    show
):
    """
    An overall function that takes the weekly survey data, limits
    it to just the time when they were symptomatic (+7 days), and 
    then converts it to wide format and generates "mean" columns
    across all survey responses for the time frame.
    
    :param data: Pandas df.
    :param demog_df: A Pandas df that contains 'record_id' and 
    'sx_resolution_date' for each subject. 
    :param vars_to_mean: A list of variables that need mean columns.
    :param save: To save the figures.
    :param show: To show the figures.
    :return: Pandas df with weekly survey data. 
    """
    # make a copy of demog
    demog_df_temp = demog_df.copy
    # combine columns; different variables depending on MEDIC group...
    weekly['exercise_feelings'] = weekly['exercise_feelings'].fillna(
        weekly['exercise5days_feelings'])
    weekly['exercise_whynot_other'] = weekly['exercise_whynot_other'].fillna(
        weekly['exercise5days_whynot_other'])

    # combine chekbox cols too
    weekly['exercise_whynot___0'] = (
        weekly['exercise_whynot___0'] + weekly['exercise5days_whynot___0'])
    weekly['exercise_whynot___1'] = (
        weekly['exercise_whynot___1'] + weekly['exercise5days_whynot___1'])
    weekly['exercise_whynot___2'] = (
        weekly['exercise_whynot___2'] + weekly['exercise5days_whynot___2'])
    weekly['exercise_whynot___3'] = (
        weekly['exercise_whynot___3'] + weekly['exercise5days_whynot___3'])
    weekly['exercise_whynot___4'] = (
        weekly['exercise_whynot___4'] + weekly['exercise5days_whynot___4'])
    weekly['exercise_whynot___5'] = (
        weekly['exercise_whynot___5'] + weekly['exercise5days_whynot___5'])
    weekly['exercise_whynot___99'] = (
        weekly['exercise_whynot___99'] + weekly['exercise5days_whynot___99'])

    # drop extra cols
    weekly = weekly.drop(columns=[
        'exercise5days_feelings', 'exercise5days_whynot___0',
        'exercise5days_whynot___1', 'exercise5days_whynot___2',
        'exercise5days_whynot___3', 'exercise5days_whynot___4', 
        'exercise5days_whynot___5', 'exercise5days_whynot___99',
        'exercise5days_whynot_other'])

    # limit to just when still symptomatic
    weekly_merged = weekly.merge(
        demog_df_temp[['record_id', 'sx_resolution_date']],
        on='record_id',
        how='left'
    )

    # convert to date-time format
    weekly_merged['sx_resolution_date'] = pd.to_datetime(
        weekly_merged['sx_resolution_date']
    )

    # only keep if survey is within 7-days of sx_resolution_date
    weekly_included = weekly_merged[
        (weekly_merged['weekly_date'] <= (
            weekly_merged['sx_resolution_date'] + pd.Timedelta(days=7)
        )) | 
        (weekly_merged['sx_resolution_date'].isna())
    ]

    # drop extra column now
    weekly_included = weekly_included.drop(columns='sx_resolution_date')

    # print some stuff
    print(
        f"Maximum number of surveys completed:", 
        f"{weekly_included['redcap_repeat_instance'].max()}"
    )

    # convert to wide
    wide_df = weekly_included.pivot(
        index='record_id',
        columns='redcap_repeat_instance',
        values=weekly_included.columns.drop(
            ['record_id', 'redcap_repeat_instance']).tolist()
    )

    # fix naming
    wide_df.columns = [f"{col}_wk{week}" for col, week in wide_df.columns]
    wide_df = wide_df.reset_index()

    # create mean cols
    wide_df['number_surveys'] = weekly_included.groupby('record_id').size().values
    for var in vars_to_mean:
        var_cols = [col for col in wide_df.columns if col.startswith(f"{var}_wk")]
        wide_df[f"{var}_mean"] = wide_df[var_cols].mean(axis=1)

    # plot
    for var in vars_to_mean:
        col = f"{var}_mean"
        mj_hist(
            data=wide_df,
            x=col,
            x_label=col,
            title=f"{col} across weeks",
            kde=True,
            save=save,
            show=show
        )
    
    return wide_df
