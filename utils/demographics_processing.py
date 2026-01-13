import pandas as pd
import numpy as np

from utils.plots.exploration import mj_hist

### Function for converting the demographics data to wide format
def demog_processing(
        data,
        repeated_cols,
        interesting_cols,
        show=True
    ):
    """
    A function for converting our demographics data to wide format.

    :param data: Pandas df. 
    :param repeated_cols: A list of the columns with repeated measures data.
    :param interesting_cols: A list of columns that I want explored as 
    histograms. 
    :param show: To show the figures or not.
    :return: A Pandas df with the processed data in wide format. 
    """
    temp_df = data.copy()

    # individual visit data
    event = 'redcap_event_name'
    v1 = temp_df[temp_df[event] == 'initial_visit_arm_1'].copy()
    v2 = temp_df[temp_df[event] == 'symptom_resolution_arm_1'].copy()
    v3 = temp_df[temp_df[event] == '8week_fu_arm_1'].copy()
    print(
        f"Subjects with visit 1 data: N = {len(v1)}"
        f"\nVisit 2: N = {len(v2)}"
        f"\nVisit 3: N = {len(v3)}"
    )

    # get our repeated measures
    v2_repeats = v2[['record_id'] + repeated_cols].rename(
        columns={col: f"{col}_v2" for col in repeated_cols}
    )
    v3_repeats = v3[['record_id'] + repeated_cols].rename(
        columns={col: f"{col}_v3" for col in repeated_cols}
    )

    # merge on outer probably
    wide_df = v1.merge(v2_repeats, on='record_id', how='outer')
    wide_df = wide_df.merge(v3_repeats, on='record_id', how='outer')
    wide_df = wide_df.drop(columns=[event])

    # show figs for interesting columns - do not save
    if show:
        for col in interesting_cols:
            mj_hist(
                data=wide_df,
                x=col,
                x_label=col,
                title=f"{col} distribution",
                kde=True,
                save=False,
                show=True
            )

    return wide_df.copy()