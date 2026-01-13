import pandas as pd
import numpy as np


# a function for applying those things
# build the plotting function in ./utils/plots

### log transform function
def log_transform(data, columns):
    """
    A simple log-transformation of the desired columns
    
    :param data: Self explanatory. Requires Pandas df. 
    :param columns: Coumns to windsorize. Expects a list. 
    :return: A Pandas df with all columns (include logged and not).
    """
    temp_df = data.copy()

    for col in columns:
        if (temp_df[col] <= 0).any():
            print(f"Zero or negative values in {col}, cannot log")
        else:
            temp_df[col] = np.log(temp_df[col])
    
    return temp_df


### windsorize function
def windsorize(data, columns, Upercentile, Lpercentile, log=False):
    """
    A function for windsorizing the data at a percentile. 
    Windsorizing pulls values above a percentile and sets them down 
    to that specific percentile value. 
    
    :param data: Self explanatory. Requires Pandas df. 
    :param columns: Coumns to windsorize. Expects a list. 
    :param Upercentile: Upper percentile cut off. Expects integer.
    :param Lpercentile: Lower percentile cut off. Expects integer.
    :param log: If True, will log-transform after windsorizing.
    :return: A Pandas df with all columns (include windsorized and not).
    """
    temp_df = data.copy()
    
    for col in columns:
        Upct = np.percentile(temp_df[col].dropna(), Upercentile)
        Lpct = np.percentile(temp_df[col].dropna(), Lpercentile)
        temp_df[col] = temp_df[col].where(temp_df[col] <= Upct, Upct)
        temp_df[col] = temp_df[col].where(temp_df[col] >= Lpct, Lpct)
    
    if log:
        temp_df = log_transform(temp_df, columns)
    
    return temp_df

### LOQ method
def loq_limiter(data, columns, upper, lower, middle=False, log=False):
    """
    A limit of quantification (LOQ) method for dealing with outliers.
    You set the quanterix upper and lower limits of quantification 
    and this will re-set patient values above/below that to the 
    middle point between their value and the U/L-LOQ, or will set 
    directly to the U/L-LOQ depending on if middle is True/False. 

    :param data: Self explanatory. Requires Pandas df. 
    :param columns: Columns to LOQ limit. Expects a list. 
    :param upper: The quanterix upper LOQ.
    :param lower: The quanterix lower LOQ.
    :param middle: If True, finds the mid-point between the subject 
    value and the L/U-LOQ. If False, sets the subject value just to 
    the L/U-LOQ.
    :param log: If True, will log-transform after windsorizing.
    :return: A Pandas df with all columns (include loq_limitted and not).
    """
    temp_df = data.copy()

    for col in columns:
        if middle:
            # upper limit
            temp_df[col] = temp_df[col].where(
                temp_df[col] <= upper, 
                (temp_df[col] + upper) / 2
            )
            # lower limit
            temp_df[col] = temp_df[col].where(
                temp_df[col] >= lower,
                (temp_df[col] + lower) / 2
            )
        else:
            # upper limit
            temp_df[col] = temp_df[col].where(
                temp_df[col] <= upper, 
                upper
            )
            # lower limit
            temp_df[col] = temp_df[col].where(
                temp_df[col] >= lower,
                lower
            )

    if log:
        temp_df = log_transform(temp_df, columns)

    return temp_df

### Actually applying the LOQ method
def loq_applied(data, middle=False, log=False):
    """
    Actually applying the LOQ method with quanterix upper and 
    lower LOQ's defined.
    
    :param data: The starting dataset (should be the raw sample values).
    :param middle: To include the middle option (see loq_limiter above).
    :param log: To log or not to log, that is the question...
    :return: Pandas df of transformed data.
    """
    temp_df = data.copy()

    # UCH-L1
    temp_df = loq_limiter(
        data=temp_df,
        columns=['uchl1_con_v1', 'uchl1_con_v2', 'uchl1_con_v3'],
        upper=40000,
        lower=9.60,
        middle=middle,
        log=log
        )

    # GFAP
    temp_df = loq_limiter(
        data=temp_df,
        columns=['gfap_con_v1', 'gfap_con_v2', 'gfap_con_v3'],
        upper=4000,
        lower=0.933,
        middle=middle,
        log=log
        )

    # NF-L
    temp_df = loq_limiter(
        data=temp_df,
        columns=['nfl_con_v1', 'nfl_con_v2', 'nfl_con_v3'],
        upper=2000,
        lower=0.317,
        middle=middle,
        log=log
        )

    # IL-1beta
    temp_df = loq_limiter(
        data=temp_df,
        columns=['il1b_con_v1', 'il1b_con_v2', 'il1b_con_v3'],
        upper=48,
        lower=0.010,
        middle=middle,
        log=log
        )

    # IL-6
    temp_df = loq_limiter(
        data=temp_df,
        columns=['il6_con_v1', 'il6_con_v2', 'il6_con_v3'],
        upper=160,
        lower=0.028,
        middle=middle,
        log=log
        )

    # IL-10
    temp_df = loq_limiter(
        data=temp_df,
        columns=['il10_con_v1', 'il10_con_v2', 'il10_con_v3'],
        upper=300,
        lower=0.143,
        middle=middle,
        log=log
        )

    # TNF-alpha
    temp_df = loq_limiter(
        data=temp_df,
        columns=['tnfa_con_v1', 'tnfa_con_v2', 'tnfa_con_v3'],
        upper=400,
        lower=0.481,
        middle=middle,
        log=log
        )

    # BDNF
    temp_df = loq_limiter(
        data=temp_df,
        columns=['bdnf_con_v1', 'bdnf_con_v2', 'bdnf_con_v3'],
        upper=60000,
        lower=0.0293,
        middle=middle,
        log=log
        )
    
    return temp_df
