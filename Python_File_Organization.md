# Organization of Python Files

fitbit_data_processing.py
- To be used in every analysis that requires Fitbit data
    - Convert from long to wide 
    - Limit to just time to sx resolution
    - Define compliance and implement 
    - Calculate means and compliance numbers

redcap_data_processing.py
- full_data 
    - Can be used in any aims
- aim_1_data
    - Specifically for aim 1
        - Initial PCSI
        - Sex
        - Age
        - Time since inj
        - Time to sx res
        - Date of visit 1
        - Date of sx res
- aim_1_complement
    - Same as aim_1_data, with additions:
        - Weekly survey symptoms
        - Weekly survey bariers to EX
        - Weekly survey self-report symptoms w/ EX
- aim_2_data
    - Specifically for aim 2
- aim_3_data 
    - Specifically for aim 3


blood_assay_processing.py
- To be used in all analyses
    - BDNF and all other metabolites
    - Keep all 3 visits
    - Determine processing methods:
        - Only remove samples that are biologically impossible
        - Options:  
            1. Windorize the outliers. Take values above 95th percentile 
            and below 5th percentile and set them to the value of the 
            95th and 5th percentile. 
            2. Use Limits of Quantification (LOQ) from the Quanterix 
            data sheet to determine highest and lowest values that 
            can be quantified. 
                - Set values above/below those thresholds to the actual 
                LLOQ and ULOQ (lower/upper limits).
                - OR - Find the midpoint between the actual value and the 
                LLOQ or ULOQ. This reduces values to more realistic 
                range and also preserves ordering. 
                - OR - assume log-normal distribution and re-sample values 
                outside LOQ range from a log-normal distribution within the 
                LOQ. 
                - https://pmc.ncbi.nlm.nih.gov/articles/PMC9216349/
        - Whichever option is used, log-transform all of the proteins. 
        - Probably should do a sensitivity analysis
            - Comparing deletion of outliers or normal inclusion without 
            and processing (aside from log-transformation)
