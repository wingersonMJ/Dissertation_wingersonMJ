import pandas as pd
import numpy as np

from utils.plots.exploration import mj_hist, mj_blood_plots
from utils.blood_processing import log_transform, windsorize, loq_limiter, loq_applied
from utils.demographics_processing import demog_processing
from utils.fitbit_processing import minimum_wear_time, renaming, set_monitoring_period
from utils.fitbit_processing import compliance, wide_activity
from utils.weekly_processing import weekly_processing

### Blood pre-processing methods
def blood_preprocessing(
    blood_data_path,
    blood_cols,
    blood_labels,
    blood_save,
    blood_show,
    bdnf1_path,
    bdnf2_path,
    blood_save_path,
    blood_method
    ):
    """
    All of the necessary blood pre-processing steps. Outlined below with 
    header comments. 

    :param blood_data_path: Path to blood data.
    :param blood_cols: Columns that include the actual blood data.
    :blood_labels: A dictionary of blood columns and the desired labels 
    to use in plotting. 
    :blood_save: Do I want to save the blood figures
    :blood_show: Do I want to show the blood figures
    :bdnf1_path: The path to save BDNF - visit 1
    :bdnf2_path: The path to save BDNF - visit 2
    :blood_save_path: The path to save the final blood figs. DO NOT INCLUDE
    THE .PNG AT THE END OF THIS ONE. JUST THE RELATIVE FOLDER PATH!!
    :blood_method: Options include LOQ, Windsor, Log.
    :return: A df of the final processed blood data.
    """
    # read in data 
    blood_df = pd.read_csv(blood_data_path)

    # use windsorize, loq, and log functions
    log_blood = log_transform(data=blood_df, columns=blood_cols)
    windsor_df = windsorize(
        data=blood_df, 
        columns=blood_cols, 
        Upercentile=95, 
        Lpercentile=5, 
        log=False)
    log_windsor = windsorize(
        data=blood_df, 
        columns=blood_cols, 
        Upercentile=95, 
        Lpercentile=5, 
        log=True)
    loq_df = loq_applied(
        data=blood_df, 
        middle=False, 
        log=False)
    log_loq = loq_applied(
        data=blood_df,
        middle=False,
        log=True)
        
    # plot BDNF at both visits 
    mj_hist(
        data=log_blood,
        x="bdnf_con_v1",
        x_label="BDNF, Visit 1",
        title="Log-Transformed BDNF Concentrations",
        kde=True,
        save=blood_save,
        show=blood_show,
        path=bdnf1_path
    )
    mj_hist(
        data=log_blood,
        x="bdnf_con_v2",
        x_label="BDNF, Visit 2",
        title="Log-Transformed BDNF Concentrations",
        kde=True,
        save=blood_save,
        show=blood_show,
        path=bdnf2_path
    )

    # plot all blood data
    for col, label in blood_labels.items():
        mj_blood_plots(
        raw_df=blood_df,
        windsor_df=windsor_df,
        loq_df=loq_df,
        log_raw=log_blood,
        log_windsor=log_windsor,
        log_loq=log_loq,
        x=col,
        x_label=label,
        path=f"{blood_save_path}/{col}.png",
        save=blood_save,
        show=blood_show,
        kde=True
    )
    
    # save final blood data
    if blood_method == "LOQ":
        final_blood = log_loq.copy()
    elif blood_method == "Windsor":
        final_blood = log_windsor.copy()
    elif blood_method == "Log":
        final_blood = log_blood.copy()
    
    return final_blood

def fitbit_demog_weekly(
    demog_path,
    activity_path,
    wear_path,
    weekly_path, 
    demog_repeated_cols,
    demog_interesting_cols,
    id_mapping,
    activ_vars_to_mean,
    weekly_vars_to_mean,
    wear_time_minimum=600,
    min_monitoring_days=10,
    max_monitoring_days=28,
    days_minimum=3,
    verbose=True
    ):
    """
    A function for processing all the demographic and fitbit data together. 
    They must be processed at the same time, because the fitbit data process 
    relies on sx_time in the demog_df. 

    :param demog_path: path to demographic data.
    :param activity_path: path to activity data.
    :param wear_path: path to wear time data. 
    :param weekly_path: path to weekly data.
    :param demog_repeated_cols: a list of repeated columns in the demog data.
    :param demog_interesting_cols: a list of cols to generate plots for.
    :param id_mapping: A dict of wrong -> correct record id's.
    :param activ_vars_to_mean: A list of cols in the activity df for which 
    you want to generate a mean column across the monitoring period. 
    :param weekly_vars_to_mean: A list of cols in the weekly df to mean. 
    :param wear_time_minimum: minimum wear time to consider the day valid.
    :param min_monitoring_days: minimum length of monitoring period.
    :param max_monitoring_days: maximum length of monitoring period.
    :param days_minimum: Number of days/week needed to be included in dataset.
    :param verbose: Prints out some additional info.
    :return: final demographic activity and weekly survey datasets. 
    """
    demog_df = pd.read_csv(demog_path)
    activity_df = pd.read_csv(activity_path)
    wear_df = pd.read_csv(wear_path)
    weekly_df = pd.read_csv(weekly_path)

    # fitbit minimum wear time
    activity_df = minimum_wear_time(
        activity_df=activity_df,
        wear_df=wear_df,
        threshold=wear_time_minimum
    )

    # rename
    activity_df, wear_df, demog_df = renaming(
        activity_df=activity_df,
        wear_df=wear_df,
        demog_df=demog_df,
        id_mapping=id_mapping,
        record_id='record_id',
        verbose=verbose
    )

    # execute demog
    final_demog = demog_processing(
        data=demog_df,
        repeated_cols=demog_repeated_cols,
        interesting_cols=demog_interesting_cols,
        show=True
    )
      
    # set monitoring period
    activity_df = set_monitoring_period(
        activity_df=activity_df,
        demog_df=demog_df,
        min_days=min_monitoring_days,
        max_days=max_monitoring_days
    )

    # define compliance
    activity_df = compliance(activity_df=activity_df, days_threshold=days_minimum)

    # convert to wide
    final_activity = wide_activity(
        activity_df=activity_df,
        vars_to_mean=activ_vars_to_mean
    )

    # quickly do weekly survey part too
    weekly_df['record_id'] = weekly_df['record_id'].str.lower()
    final_weekly = weekly_processing(
        data=weekly_df,
        demog_df=final_demog,
        vars_to_mean=weekly_vars_to_mean,
        show=True
    )

    return final_demog, final_activity, final_weekly

def combine(
    final_demog, 
    final_activity,
    final_weekly,
    final_blood,
    path,
    save_as_csv=False
    ):

    final_blood['record_id'] = final_blood['record_id'].str.lower() 
    final = final_demog.merge(final_activity, on='record_id', how='outer')
    final = final.merge(final_weekly, on='record_id', how='outer')
    final = final.merge(final_blood, on='record_id', how='outer')

    if save_as_csv:
        final.to_csv(path)
    
    return final
