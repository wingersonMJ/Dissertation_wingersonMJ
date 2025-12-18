import pandas as pd
import numpy as np

import matplotlib.pyplot as plt
import seaborn as sns

plt.style.use('seaborn-v0_8-poster')

# Read in all the datasets:
demog = pd.read_csv("../Data/12.17.2025/demographics.csv")
blood = pd.read_csv("../Data/12.17.2025/blood_assay.csv")
activ = pd.read_csv("../Data/12.17.2025/activity_data.csv")
wear = pd.read_csv("../Data/12.17.2025/fitbitWearTimeViaHR_merged.csv")
weekly = pd.read_csv("../Data/12.17.2025/weekly_surveys.csv")

##########
# Demographcis processing
##########
### Convert to wide
# get data from each visit individually
visit1 = demog[demog['redcap_event_name'] == 'initial_visit_arm_1'].copy()
visit2 = demog[demog['redcap_event_name'] == 'symptom_resolution_arm_1'].copy()
visit3 = demog[demog['redcap_event_name'] == '8week_fu_arm_1'].copy()

print(len(visit1), len(visit2), len(visit3))

# define which columns have repeated measures
repeats = [
    'pcsi_total_current_fu', 'promis_physfunc_total', 'promis_anx_total', 
    'promis_dep_total', 'promis_fatig_total', 'promis_relat_total',
    'psqi_global_score', 'pedifabs_total', 'pedifabs_mvpa']

# subset to just the repeated measures, rename the repeated measures cols
visit2_subset = visit2[['record_id'] + repeats].rename(
    columns={col: f'{col}_v2' for col in repeats})

visit3_subset = visit3[['record_id'] + repeats].rename(
    columns={col: f'{col}_3' for col in repeats})

# merge - use either left or outer (left keeps all v1 subj, outer keep all)
df_wide = visit1.merge(visit2_subset, on='record_id', how='left')
df_wide = df_wide.merge(visit3_subset, on='record_id', how='left')
df_wide = df_wide.drop(columns=['redcap_event_name'])

# check for outliers
important_cols = [
    'doi_to_dx', 'doi_to_v1', 'doi_to_sxresolution', 'v1_to_v2', 
    'sxresoluton_to_v2', 'v2_to_v3', 'doi_to_rtp', 'age_visit',
    'physactivity_durat', 'physactivity_freq', 'pcsi_total_current',
    'pcsi_total_current_fu_v2', 'pcsi_total_current_fu_v3', 
    'promis_physfunc_total', 'promis_physfunc_total_v2', 
    'promis_physfunc_total_v3', 'promis_anx_total', 
    'promis_dep_total', 'promis_fatig_total', 'promis_relat_total',
    'psqi_global_score', 'pedifabs_total', 'pedifabs_mvpa',
    'promis_anx_total_v2', 'promis_dep_total_v2', 'promis_fatig_total_v2', 
    'promis_relat_total_v2', 'psqi_global_score_v2', 'pedifabs_total_v2', 
    'pedifabs_mvpa_v2', 'promis_anx_total_v3', 'promis_dep_total_v3', 
    'promis_fatig_total_v3', 'promis_relat_total_v3', 'psqi_global_score_v3',
    'pedifabs_total_v3', 'pedifabs_mvpa_v3'
]

for col in important_cols:
    sns.histplot(data=demog, x=col, kde=True)
    plt.xlabel({col})
    plt.show()

### concerning cols/values:
# 

# address concerning values

### Final demog
final_demog = demog.copy()

#############
# Blood
#############
# also check for outliers
blood_cols = blood.columns
for col in blood_cols:
    sns.histplot(data=blood, x=col, kde=True)
    plt.xlabel({col})
    plt.show()

# determine which cols have potential outliers
outlier_cols = [
    ''
]

### define methods for dealing with outliers
# windsorize - cut of at 95th pct
def windsorize(data, columns, percentile):
    new_data = data.copy()

    for col in columns:
        pct = np.percentile(new_data[col].dropna(), percentile)
        new_data[col] = new_data[col].where(new_data[col] <= pct, pct)

    return new_data

# mean of LOQ and value
def loq_limiter(data, col, uloq, lloq):
    new_data = data.copy()

    new_data[col] = new_data[col].where(new_data[col] <= uloq, 
                                        ((new_data[col] + uloq)/2))
    
    new_data[col] = new_data[col].where(new_data[col] >= lloq, 
                                        ((new_data[col] + lloq)/2))

    return new_data

# log transform
def log_trans(data, cols):
    new_data = data.copy()
    for col in cols:
        if (new_data[col] <= 0).any():
            print(f"Warning: {col} has zero or negative values")
        new_data[col] = np.log(new_data[col])

    return new_data

### Decision time
# use windsor func
blood_windsor = windsorize(blood, outlier_cols, percentile=95)

# use loq func for each col that needs it
blood_loq = loq_limiter(blood, col, uloq, lloq)
blood_loq = loq_limiter(blood_loq, col, uloq, lloq)
blood_loq = loq_limiter(blood_loq, col, uloq, lloq)
blood_loq = loq_limiter(blood_loq, col, uloq, lloq)
blood_loq = loq_limiter(blood_loq, col, uloq, lloq)
blood_loq = loq_limiter(blood_loq, col, uloq, lloq)

# log transform both
log_blood = log_trans(blood, outlier_cols)
log_windsor = log_trans(blood_windsor, outlier_cols)
log_loq = log_trans(blood_loq, outlier_cols)

# explore and chose
for col in outlier_cols:
    fig, ax = plt.subplots(nrows=3, ncols=2)
    ax[0,0].set_title("Before Log Transformations")
    sns.histplot(blood, x=col, kde=True, ax=ax[0, 0])
    ax[0,0].set_ylabel(f"{col}")
    sns.histplot(blood_windsor, x=col, kde=True, ax=ax[1, 0])
    ax[1,0].set_ylabel("Windsorized")
    sns.histplot(blood_loq, x=col, kde=True, ax=ax[2, 0])
    ax[2,0].set_ylabel("LOQ Limited")

    ax[0,1].set_title("After Log Transformations")
    sns.histplot(log_blood, x=col, kde=True, ax=ax[0, 1])
    sns.histplot(log_blood, x=col, kde=True, ax=ax[1, 1])
    sns.histplot(log_loq, x=col, kde=True, ax=ax[2, 1])

    plt.tight_layout()
    plt.show()

# final blood data 
final_blood = log_loq.copy()

##############
# Weekly surveys
##############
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
    demog[['record_id', 'sx_resolution_date']],
    on='record_id',
    how='left'
)
weekly = resolution_date[
    (resolution_date['weekly_date'] <= 
    (resolution_date['sx_resolution_date'] + pd.Timedelta(days=7))) |
    (resolution_date['sx_resolution_date'].isna())
]

weekly = weekly.drop(columns=['sx_resolution_date'])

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

# check outliers/crazy values
for col in vars:
    sns.histplot(data=weekly, x=col, kde=True)
    plt.xlabel({col})
    plt.show()

### Final weekly data
final_weekly = weekly_wide.copy()

###############
# Fitbit activity data
###############
### get MVPA column
activ['mvpa'] = activ['VeryActiveMinutes'] + activ['FairlyActiveMinutes']

### replace values with NaN if weartime <600
wear['bool'] = wear['TotalMinutesWearTime'] >= 600
activ = activ.merge(
    wear[['record_id', 'date', 'bool']], 
    on=['record_id', 'date'], 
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

# make map
id_mapping = {
    'activ_id_format_1': 'demog_id_format_1',
    'activ_id_format_2': 'demog_id_format_2',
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
activ = activ.sort_values(['record_id', 'date'])
activ['day_num'] = activ.groupby('record_id').cumcount() + 1
# filter down
activ['sx_day_num'] = activ.groupby('record_id')['date'].transform(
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

    # equation: bV / (bV + wV / days)
    obtained_icc = []
    obtained_sample_size = []
    for days in range(1, day_range + 1):
        temp_icc = b_var / ((b_var + w_var) / days)
        valid_days_per_subj = valid_data.groupby('record_id').size()
        sample_size = sum(valid_days_per_subj >= days)
        obtained_icc.append(temp_icc)
        obtained_sample_size.append(sample_size)

    # days needed to meet ICC
    days_needed = next((d for d, i in zip(range(1, day_range + 1), obtained_icc) if i >= icc), None)
    if days_needed:
        print(f"Days needed for ICC ≥ {icc}: {days_needed}")
    else:
        print(f"ICC never reaches {icc} within {day_range} days")
    
    fig, ax = plt.subplots(1, 2)
    ax[0].plot(range(1, day_range + 1), obtained_icc)
    ax[0].axhline(y=icc, color='r', linestyle='--', label=f'Target ICC = {icc}')
    ax[0].set_xlabel("Number of days of Valid Data")
    ax[0].set_ylabel(f"ICC for {var}")
    
    ax[1].plot(range(1, day_range + 1), obtained_sample_size)
    ax[1].axvline(x=days_needed, color='r', linestyle='--', 
        label=f'Days needed = {days_needed}')
    ax[1].set_xlabel("Number of days of Valid Data")
    ax[1].set_ylabel("Sample size based on number of days req.")

    plt.tight_layout()
    plt.show()

### decision time
# use functions
get_icc(data=activ, var='mvpa', icc=0.7, day_range=28)

activ_3of7 = compliance(data=activ, days_threshold=3)
activ_4of7 = compliance(data=activ, days_threshold=4)
activ_icc  = compliance(data=activ, days_threshold='')

print(len(activ_3of7['record_id'].nunique()))
print(len(activ_4of7['record_id'].nunique()))
print(len(activ_icc ['record_id'].nunique()))

### convert to wide 
activ_4of7 = activ_4of7.sort_values(['record_id', 'date'])
activ_4of7['day_num'] = activ_4of7.groupby('record_id').cumcount() + 1
activ_wide = activ_4of7.pivot(
    index='record_id',
    columns='day_num',
    values=activ_4of7.columns.drop(['record_id', 'day_num']).tolist()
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
final_activ = activ_wide

###########
# Combine data into one: fitbit, blood, demog, weekly
# Using:
# ADD PARAMS USED HERE!!
###########
# Merge all dataframes together
final = final_demog.merge(final_activ, on='record_id', how='outer')
final = final.merge(final_weekly, on='record_id', how='outer')
final = final.merge(final_blood, on='record_id', how='outer')

# save as csv 
final.to_csv("../Data/12.17.2025/final_dataset.csv")