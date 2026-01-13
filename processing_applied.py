from utils.data_processing_steps import blood_preprocessing
from utils.data_processing_steps import fitbit_demog_weekly, combine

### Decision-making time! What thresholds do you want?
blood_method = "Log" 
wear_time_minimum = 600
min_monitoring_days = 10
max_monitoring_days = 28
days_minimum = 3
# variables and maps and such

### Process blood
final_blood = blood_preprocessing(
    blood_path=,
    blood_cols=,
    blood_labels=,
    blood_save=,
    blood_show=,
    bdnf1_path=,
    bdnf2_path=,
    blood_path=,
    blood_method=blood_method
)

### Process Fitbit, demographics, and weekly survey data
final_demog, final_activity, final_weekly = fitbit_demog_weekly(
    demog_path=,
    activity_path=,
    wear_path=,
    weekly_path=,
    demog_repeated_cols=,
    demog_interesting_cols=,
    id_mapping=,
    activ_vars_to_mean=,
    wear_time_minimum=wear_time_minimum,
    min_monitoring_days=min_monitoring_days,
    max_monitoring_days=max_monitoring_days,
    days_minimum=days_minimum,
    verbose=True
)

### combine cols
final = combine(
    final_demog=final_demog,
    final_activity=final_activity,
    final_weekly=final_weekly,
    final_blood=final_blood,
    path=,
    save_as_csv=True
)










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