import pandas as pd

from utils.fitbit_processing import minimum_wear_time, renaming

pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)


blood_data_path = "../Data/12.17.2025/blood_assay.csv"
demog_path = "../Data/12.17.2025/demographics.csv"
activity_path = "../Data/12.17.2025/activity_data.csv"
wear_path = "../Data/12.17.2025/fitbitWearTimeViaHR_merged.csv"
weekly_path = "../Data/12.17.2025/weekly_surveys.csv"


activ = pd.read_csv(activity_path)
wear = pd.read_csv(wear_path)
blood = pd.read_csv(blood_data_path)
demog = pd.read_csv(demog_path)
weekly = pd.read_csv(weekly_path)

# Minimum wear time
activ.columns
activ.head(4) 

wear.columns
print(wear.iloc[1688:1692,:])

new_activ = minimum_wear_time(
    activ,
    wear,
    threshold=600
    )

new_activ.columns
new_activ.head(4)
# works!


# renaming
id_mapping = {
    'chcoconcussionmribch031@gmail.com': 'bch_031',
    'chcoconcussionmribch033@gmail.com': 'bch_033',
}

demog.head(3)
demog.columns
wear.head(3)
wear.columns
new_activ.head(3)
new_activ.columns

new_new_activ, new_wear, new_demog = renaming(
    new_activ,
    wear,
    demog,
    id_mapping,
    record_id='record_id',
    verbose=True
    )

new_demog.head(3)
new_wear.head(3)
new_new_activ.head(3)
# works

# demog processing
from utils.demographics_processing import demog_processing
new_demog.head(6)
new_demog.columns

new_new_demog = demog_processing(
    data=new_demog,
    repeated_cols=[
    'pcsi_total_current_fu', 'promis_physfunc_total', 'promis_anx_total', 
    'promis_dep_total', 'promis_fatig_total', 'promis_relat_total',
    'psqi_global_score', 'pedifabs_total', 'pedifabs_mvpa'
    ],
    interesting_cols=[
    'age_visit', 'doi_to_v1', 'doi_to_sxresolution', 'pcsi_total_current',
    'pcsi_total_current_fu_v2'
    ],
    show=False
)

new_new_demog.head(3)
new_new_demog.columns
# works

# set_monitoring_period
from utils.fitbit_processing import set_monitoring_period

new_new_activ.head(5)
new_new_demog.head(11)

newest_activ = set_monitoring_period(
    activity_df=new_new_activ,
    demog_df=new_new_demog,
    min_days=10,
    max_days=28
)

newest_activ.columns
newest_activ.head(15)
print(wear.iloc[1600:1700,:])
# works!

# compliance
from utils.fitbit_processing import compliance
compliant_activity = compliance(newest_activ, days_threshold=3)

compliant_activity.head()
# Works?

# wide_activity
from utils.fitbit_processing import wide_activity
wide = wide_activity(
    compliant_activity,
    vars_to_mean= [
    'TotalSteps', 'VeryActiveMinutes', 'FairlyActiveMinutes',
    'LightlyActiveMinutes', 'SedentaryMinutes', 'mvpa'
    ]
    )

wide.to_csv("./test.csv")