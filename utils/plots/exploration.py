# add in exploratory ploting functions

# a function for plotting the blood data 

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

plt.style.use('seaborn-v0_8-poster')

### Simple histogram
def mj_hist(data, x, x_label, 
            title, path, kde=True,
            save=True, show=True,
            y_label="Count (n)"
            ):
    """
    Simple histogram method, defining so it's consistent throughout
    the project.
    
    :param data: Pandas df.
    :param x: Variable to histogram. Expects string.
    :param x_label: Label for x_axis. Expects string.
    :param y_label: Label for y_axis. Defualts to "Count (n)".
    :param title: Title for graph. Expects string.
    :param kde: Do I want a KDE plotted on top?
    :param path: Save path.
    :param save: To save or not?
    :param show: To show the plot or not?
    """
    sns.histplot(
        data=data, 
        x = x,
        kde = kde)
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.title(title)
    plt.tight_layout()
    if save:
        plt.savefig(path, bbox_inches='tight', dpi=300)
    if show:
        plt.show()
    plt.close()


### Blood data plotting
def mj_blood_plots(
    raw_df,
    windsor_df,
    loq_df,
    log_raw,
    log_windsor,
    log_loq,
    x,
    x_label,
    path,
    save=True,
    show=True,
    kde=True
    ):
    """
    Make subplots comparing different methods for dealing with blood
    outliers. 
    
    :param raw_df: The raw values for samples. Pandas df.
    :param windsor_df: Windsorized values for samples. Pandas df.
    :param loq_df: LOQ-limitted values for samples. Pandas df.
    :param log_raw: Log-transformed of raw.
    :param log_windsor: Log-transformed of windsorized.
    :param log_loq: Log-transformed of LOQ.
    :param x: Column to explore.
    :param x_label: The label that applies to the x variable. String.
    :param path: Save path.
    :param save: To save or not. Default is True.
    :param show: To show. Default is True. 
    :param kde: To include KDE. Default is True.
    """
    fig, ax = plt.subplots(nrows=3, ncols=2, figsize=(12, 10))

    ax[0,0].set_title("Before Log Transformations")
    ax[0,1].set_title("After Log Transformations")

    ax[0,0].set_ylabel(f"Raw {x_label}")
    ax[1,0].set_ylabel("Windsorized")
    ax[2,0].set_ylabel("LOQ-Limited")

    sns.histplot(raw_df, x=x, kde=kde, ax=ax[0, 0])
    sns.histplot(windsor_df, x=x, kde=kde, ax=ax[1, 0])
    sns.histplot(loq_df, x=x, kde=kde, ax=ax[2, 0])

    sns.histplot(log_raw, x=x, kde=kde, ax=ax[0, 1])
    sns.histplot(log_windsor, x=x, kde=kde, ax=ax[1, 1])
    sns.histplot(log_loq, x=x, kde=kde, ax=ax[2, 1])

    plt.tight_layout()
    if save:
        plt.savefig(path, bbox_inches='tight', dpi=300)
    if show:
        plt.show()
    plt.close()




##############
# Weekly surveys
##############
weekly.head()
weekly.columns

### need to combine columns
weekly['exercise_feelings'] = weekly['exercise_feelings'].fillna(
    weekly['exercise5days_feelings'])
weekly['exercise_whynot_other'] = weekly['exercise_whynot_other'].fillna(
    weekly['exercise5days_whynot_other'])

# combine the checkbox cols too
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

### limit to just when still symptomatic
resolution_date = weekly.merge(
    df_wide[['record_id', 'sx_resolution_date']],
    on='record_id',
    how='left'
)

resolution_date.head()
resolution_date.columns

# Convert to datetime
resolution_date['sx_resolution_date'] = pd.to_datetime(
    resolution_date['sx_resolution_date'])

# check that weekly survey date is within 7 days of sx res date
weekly = resolution_date[
    (resolution_date['weekly_date'] <= 
    (resolution_date['sx_resolution_date'] + pd.Timedelta(days=7))) |
    (resolution_date['sx_resolution_date'].isna())
]

weekly = weekly.drop(columns=['sx_resolution_date'])

# check rows and cols
weekly.head(25)
weekly.columns
weekly['redcap_repeat_instance'].max()

#### convert to wide format
weekly_wide = weekly.pivot(
    index='record_id',
    columns='redcap_repeat_instance',
    values=weekly.columns.drop(['record_id', 'redcap_repeat_instance']).tolist()
)
# fix naming
weekly_wide.columns = [f'{col}_wk{week}' for col, week in weekly_wide.columns]
weekly_wide = weekly_wide.reset_index()

# create mean cols
weekly_wide['num_surveys'] = weekly.groupby('record_id').size().values
vars = ['weekly_headache', 'weekly_dizziness', 
        'weekly_worries', 'weekly_sadness']
for var in vars:
    var_cols = [col for col in weekly_wide.columns if col.startswith(f'{var}_wk')]    
    weekly_wide[f'{var}_mean'] = weekly_wide[var_cols].mean(axis=1)

# check cols
weekly_wide.head()
weekly_wide.columns

# check outliers/crazy values
for col in vars:
    sns.histplot(data=weekly_wide, x=f"{col}_mean", kde=True)
    plt.xlabel({col})
    plt.show()

### Final weekly data
final_weekly = weekly_wide.copy()

###############
# Fitbit activity data
###############
### get MVPA column
activ['mvpa'] = activ['VeryActiveMinutes'] + activ['FairlyActiveMinutes']

# rename day column
wear = wear.rename(columns={'Day': 'ActivityDate'})

### replace values with NaN if weartime <600
wear['bool'] = wear['TotalMinutesWearTime'] >= 600
activ = activ.merge(
    wear[['record_id', 'ActivityDate', 'bool']], 
    on=['record_id', 'ActivityDate'], 
    how='left'
)
activ.loc[activ['bool'] == False, activ.loc[:, 'TotalSteps':'bool'].columns[:-1]] = np.nan

### fix record_id col to match demog naming
activ_ids = set(activ['record_id'].unique())
demog_ids = set(demog['record_id'].unique())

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

# make demog lower case
demog['record_id'] = demog['record_id'].str.lower()
activ['record_id'] = activ['record_id'].str.lower()
wear['record_id'] = wear['record_id'].str.lower() 

# make map
id_mapping = {
    'chcoconcussionmribch031@gmail.com': 'bch_031',
    'chcoconcussionmribch033@gmail.com': 'bch_033',
}

# use map
activ['record_id'] = activ['record_id'].replace(id_mapping)
wear['record_id'] = wear['record_id'].replace(id_mapping)

### cut down to just days still symptomatic
# but need minimum of 10 days, but max of 28
activ = activ.merge(
    demog[['record_id', 'sx_resolution_date']], 
    on='record_id', 
    how='left'
)
activ = activ.sort_values(['record_id', 'ActivityDate'])
activ['day_num'] = activ.groupby('record_id').cumcount() + 1
# filter down
activ['sx_day_num'] = activ.groupby('record_id')['ActivityDate'].transform(
    lambda x: (x <= activ.loc[x.index, 'sx_resolution_date']).sum())
activ['cutoff_day'] = activ.groupby('record_id')['sx_day_num'].transform(
    lambda x: max(10, min(x.iloc[0], 28)))

# Filter to keep only days <= cutoff_day
activ = activ[activ['day_num'] <= activ['cutoff_day']]
activ = activ.drop(columns=['sx_resolution_date', 'day_num', 'sx_day_num', 'cutoff_day'])

### days with <500 steps?
print(len(activ[activ['TotalSteps']<500]))

##############
# Fitbit compliance thresholds
##############
### define compliance threshold rules
# >3 or 4 days per week with valid wear time
def compliance(data, days_threshold):
    days_threshold = np.round((days_threshold/7), 4)

    compliant = data.groupby('record_id')['bool'].mean()
    compliant_subjects = compliant[compliant >= days_threshold].index
    subjects_to_keep = data[data['record_id'].isin(compliant_subjects)]
    return subjects_to_keep

# ICC method
def get_icc(data, var, icc, day_range):
    valid_data = data[data['bool'] == True]
    
    # Calculate total monitoring days per subject
    total_days_per_subj = data.groupby('record_id').size()
    weeks_per_subj = total_days_per_subj / 7

    # within subj var
    subject_means = valid_data.groupby('record_id')[var].mean()
    within_vars = []
    for subj in valid_data['record_id'].unique():
        subj_data = valid_data[valid_data['record_id'] == subj][var]
        subj_mean = subject_means[subj]
        within_diffs = (subj_data - subj_mean) ** 2
        within_vars.append(np.nanmean(within_diffs))
    w_var = np.nanmean(within_vars)

    # btwn subj var
    overall_mean = np.nanmean(valid_data[var])
    btwn_diffs = (subject_means - overall_mean) ** 2
    b_var = np.nanmean(btwn_diffs)

    days_array = np.arange(0.5, day_range + 0.5, 0.5)
    obtained_icc = []
    obtained_sample_size = []
    for days_per_week in days_array:
        temp_icc = b_var / ((b_var + w_var) / days_per_week)
        
        valid_days_per_subj = valid_data.groupby('record_id').size()
        required_days = (days_per_week / 7) * total_days_per_subj
        
        sample_size = sum(valid_days_per_subj >= required_days[valid_days_per_subj.index])
        
        obtained_icc.append(temp_icc)
        obtained_sample_size.append(sample_size)

    # days needed to meet ICC
    days_needed = next((d for d, i in zip(days_array, obtained_icc) if i >= icc), None)
    if days_needed:
        print(f"Days per week needed for ICC ≥ {icc}: {days_needed}/7")
    else:
        print(f"ICC never reaches {icc} within {day_range} days per week")
    
    fig, ax = plt.subplots(1, 2)
    ax[0].plot(days_array, obtained_icc)
    ax[0].axhline(y=icc, color='r', linestyle='--', label=f'Target ICC = {icc}')
    ax[0].set_xlabel("Number of Valid Days Per Week")
    ax[0].set_ylabel(f"ICC for {var}")
    
    ax[1].plot(days_array, obtained_sample_size)
    ax[1].axvline(x=days_needed, color='r', linestyle='--', 
        label=f'Days/week needed = {days_needed}')
    ax[1].set_xlabel("Number of Valid Days Per Week Required")
    ax[1].set_ylabel("Sample size")

    plt.tight_layout()
    plt.show()

### decision time
# use functions
get_icc(data=activ, var='mvpa', icc=0.7, day_range=7)

activ_3of7 = compliance(data=activ, days_threshold=3)
activ_4of7 = compliance(data=activ, days_threshold=4)
activ_icc  = compliance(data=activ, days_threshold=2)

print((activ_3of7['record_id'].nunique()))
print((activ_4of7['record_id'].nunique()))
print((activ_icc ['record_id'].nunique()))

###########
# compliance threshold selecter:
threshold = activ_icc.copy()
###########

### convert to wide 
threshold = threshold.sort_values(['record_id', 'ActivityDate'])
threshold['day_num'] = threshold.groupby('record_id').cumcount() + 1
activ_wide = threshold.pivot(
    index='record_id',
    columns='day_num',
    values=threshold.columns.drop(['record_id', 'day_num']).tolist()
)
# fix column names
activ_wide.columns = [f'{col}_day{day}' for col, day in activ_wide.columns]
activ_wide = activ_wide.reset_index()

### add mean mvpa col for timeframe
vars_to_average = [
    'TotalSteps', 'VeryActiveMinutes', 'FairlyActiveMinutes',
    'LightlyActiveMinutes', 'SedentaryMinutes', 'mvpa']
for var in vars_to_average:
    var_cols = [col for col in activ_wide.columns if col.startswith(f'{var}_day')]
    activ_wide[f'{var}_mean'] = activ_wide[var_cols].mean(axis=1)

### check outliers in mean vals
mean_vars = [f'{var}_mean' for var in vars_to_average]
for var in mean_vars:
    sns.histplot(data=activ_wide, x=var, kde=True)
    plt.xlabel({var})
    plt.show()

### final fitbit data
final_activ = activ_wide.copy()

###########
# Combine data into one: fitbit, blood, demog, weekly
# Using:
# ADD PARAMS USED HERE!!
###########
final_weekly['record_id'] = final_weekly['record_id'].str.lower() 
final_blood['record_id'] = final_blood['record_id'].str.lower() 
final_demog['record_id'] = final_demog['record_id'].str.lower() 

# Merge all dataframes together
final = final_demog.merge(final_activ, on='record_id', how='outer')
final = final.merge(final_weekly, on='record_id', how='outer')
final = final.merge(final_blood, on='record_id', how='outer')

# save as csv 
final.to_csv("../Data/12.17.2025/final_dataset.csv")

##########
# Check sample sizes!
final = pd.read_csv("../Data/12.17.2025/final_dataset.csv")
##########

## Check pt's not in fitabase
activ['record_id'] = activ['record_id'].str.lower()
fitabase_ids = set(activ['record_id'].unique())
final_ids = set(final['record_id'].unique())

not_in_fitabase = final_ids - fitabase_ids
only_in_fitabase = fitabase_ids - final_ids

print("\nNot in fitabase:")
print(sorted(not_in_fitabase))

print("\nOnly in fitabase:")
print(sorted(only_in_fitabase))

## Check columns and data
final.columns
print(final['mvpa_mean'].notna().sum())
print(final['doi_to_sxresolution'].notna().sum())

rows_with_both = (
    final[final['mvpa_mean'].notna() & 
    final['sx_resolution_date'].notna()].shape[0])
print(f"Rows with non-NaN mean_mvpa AND sx_time: {rows_with_both}")

##########
rows_with_both = (
    final[final['mvpa_mean'].notna() & 
    final['bdnf_con_v1'].notna()].shape[0])
print(f"Rows with non-NaN mean_mvpa AND bdnf_con_v1: {rows_with_both}")

rows_with_both = (
    final[final['mvpa_mean'].notna() & 
    final['bdnf_con_v2'].notna()].shape[0])
print(f"Rows with non-NaN mean_mvpa AND bdnf_con_v2: {rows_with_both}")

rows_with_both = (
    final[final['mvpa_mean'].notna() & 
    final['bdnf_con_v1'].notna() &
    final['bdnf_con_v2'].notna()].shape[0])
print(f"Rows with non-NaN mean_mvpa AND bdnf_con_v2&3: {rows_with_both}")

###########
rows_with_both = (
    final[final['mvpa_mean'].notna() & 
    final['promis_anx_total_v3'].notna()].shape[0])
print(f"Rows with non-NaN mean_mvpa AND promis_anx_total_v3: {rows_with_both}")

rows_with_both = (
    final[final['mvpa_mean'].notna() & 
    final['promis_dep_total_v3'].notna()].shape[0])
print(f"Rows with non-NaN mean_mvpa AND promis_dep_total_v3: {rows_with_both}")

rows_with_both = (
    final[final['mvpa_mean'].notna() & 
    final['psqi_global_score_v3'].notna()].shape[0])
print(f"Rows with non-NaN mean_mvpa AND psqi_global_score_v3: {rows_with_both}")

# missing time_sx
print(final['sx_resolution_date'].isna().sum())

print(f"\nIDs only in demog: {len(only_in_demog)}...")
print(sorted(only_in_demog))