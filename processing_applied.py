from utils.data_processing_steps import blood_preprocessing
from utils.data_processing_steps import fitbit_demog_weekly, combine

### data paths
blood_data_path = "../Data/12.17.2025/blood_assay.csv"
demog_path = "../Data/12.17.2025/demographics.csv"
activity_path = "../Data/12.17.2025/activity_data.csv"
wear_path = "../Data/12.17.2025/fitbitWearTimeViaHR_merged.csv"
weekly_path = "../Data/12.17.2025/weekly_surveys.csv"

### save paths
final_save_path = "../Data/final.csv"
bdnf1_path = "./figs/data_processing/bdnf1_kde.png"
bdnf2_path = "./figs/data_processing/bdnf2_kde.png"
blood_save_path = "./figs/data_processing/blood_processing"

### Decision-making time! What thresholds do you want?
blood_method = "Log" 
wear_time_minimum = 600
min_monitoring_days = 10
max_monitoring_days = 28
days_minimum = 3

# variables and maps and such. You may have to update this section as needed.
blood_cols = [
    'uchl1_con_v1', 'gfap_con_v1', 'nfl_con_v1', 'il1b_con_v1',
    'il6_con_v1', 'il10_con_v1', 'tnfa_con_v1', 'bdnf_con_v1', 
    'uchl1_con_v2', 'gfap_con_v2', 'nfl_con_v2', 'il1b_con_v2',
    'il6_con_v2', 'il10_con_v2', 'tnfa_con_v2', 'bdnf_con_v2', 
    'uchl1_con_v3', 'gfap_con_v3', 'nfl_con_v3', 'il1b_con_v3',
    'il6_con_v3', 'il10_con_v3', 'tnfa_con_v3', 'bdnf_con_v3', 
]
blood_labels = {
    'uchl1_con_v1': 'UCH-L1', 
    'gfap_con_v1': 'GFAP', 
    'nfl_con_v1': 'NF-L', 
    'il1b_con_v1': 'IL-1beta',
    'il6_con_v1': 'IL-6', 
    'il10_con_v1': 'IL-10',
    'tnfa_con_v1': 'TNF-alpha', 
    'bdnf_con_v1': 'BDNF', 
    'uchl1_con_v2': 'UCH-L1', 
    'gfap_con_v2': 'GFAP', 
    'nfl_con_v2': 'NF-L', 
    'il1b_con_v2': 'IL-1beta',
    'il6_con_v2': 'IL-6', 
    'il10_con_v2': 'IL-10', 
    'tnfa_con_v2': 'TNF-alpha', 
    'bdnf_con_v2': 'BDNF', 
    'uchl1_con_v3': 'UCH-L1', 
    'gfap_con_v3': 'GFAP', 
    'nfl_con_v3': 'NF-L', 
    'il1b_con_v3': 'IL-1beta',
    'il6_con_v3': 'IL-6', 
    'il10_con_v3': 'IL-10', 
    'tnfa_con_v3': 'TNF-alpha', 
    'bdnf_con_v3': 'BDNF'
}
demog_repeated_cols = [
    'pcsi_total_current_fu', 'promis_physfunc_total', 'promis_anx_total', 
    'promis_dep_total', 'promis_fatig_total', 'promis_relat_total',
    'psqi_global_score', 'pedifabs_total', 'pedifabs_mvpa'
]
demog_interesting_cols = [
    'age_visit', 'doi_to_v1', 'doi_to_sxresolution', 'pcsi_total_current',
    'pcsi_total_current_fu_v2'
]
id_mapping = {
    'chcoconcussionmribch031@gmail.com': 'bch_031',
    'chcoconcussionmribch033@gmail.com': 'bch_033',
}
activ_vars_to_mean = [
    'TotalSteps', 'VeryActiveMinutes', 'FairlyActiveMinutes',
    'LightlyActiveMinutes', 'SedentaryMinutes', 'mvpa'
]
weekly_vars_to_mean = [
    'weekly_headache', 'weekly_dizziness', 
    'weekly_worries', 'weekly_sadness'
]

### Process blood
final_blood = blood_preprocessing(
    blood_data_path=blood_data_path,
    blood_cols=blood_cols,
    blood_labels=blood_labels,
    blood_save=False,
    blood_show=False,
    bdnf1_path=bdnf1_path,
    bdnf2_path=bdnf2_path,
    blood_save_path=blood_save_path,
    blood_method=blood_method
) # returns final blood df, bdnf plots, and blood_processing plots

### Process Fitbit, demographics, and weekly survey data
final_demog, final_activity, final_weekly = fitbit_demog_weekly(
    demog_path=demog_path,
    activity_path=activity_path,
    wear_path=wear_path,
    weekly_path=weekly_path,
    demog_repeated_cols=demog_repeated_cols,
    demog_interesting_cols=demog_interesting_cols,
    id_mapping=id_mapping,
    activ_vars_to_mean=activ_vars_to_mean,
    weekly_vars_to_mean=weekly_vars_to_mean,
    wear_time_minimum=wear_time_minimum,
    min_monitoring_days=min_monitoring_days,
    max_monitoring_days=max_monitoring_days,
    days_minimum=days_minimum,
    verbose=True,
    demog_show=False
)

### combine datasets
final = combine(
    final_demog=final_demog,
    final_activity=final_activity,
    final_weekly=final_weekly,
    final_blood=final_blood,
    path=final_save_path,
    save_as_csv=True
)

### Check columns and data
#########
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