# Wingerson MJ - Dissertation Progress

This project will track my progress toward dissertation completion.  

**Expected Defense:** 
May - July, 2026


## Task tracking:

**Where am I at in the process and what tasks am I working on?**  

#### Tracking of final study participants:
| Task                                                          | Completed? |
| ------------------------------------------------------------- | :--------: |
| CHCOEx_083 - Visit 3 (this week)                              | Y          |
| CHCOEx_085 - Visit 3 (at 56-days post-v3)                     |            |
| CHCOEx_086 - Visit 3 (around 2/5)                             |            |
| CHCOEx_087 - Visit 3 (around 1/15)                            |            |
| CHCOEx_088 - Visit 3 (around 1/15)                            |            |
| CHCOEx_089 - Visit 2 (this week)                              | Y          |
| CHCOEx_089 - Visit 3 (around 3/11)                            |            |
| bch_058 - Visit 3 (at 56-days)                                |            |
| bch_059 - Visit 3 (around 2/4)                                |            |
|                                                               |            |
| Add to Fitabase:                                              |            |
|     bch_024 - Logged-in on BCH_015 account                    | Y          |
|     bch_025 - Lost to f/u                                     | Y          |
|     bch_028 - Lost to f/u                                     | Y          |
|     bch_032 - Lost to f/u                                     | Y          |
|     bch_036 - Entered!                                        | Y          |
|     bch_048 - Lost to f/u                                     | Y          |
|     bch_055 - Entered!                                        | Y          |
|     bch_058 - Entered!                                        | Y          |
|     bch_059 - No account                                      | Y          |
|     CHCOEx_003 - No fitbit data                               | Y          |
|     CHCOEx_004 - Participant changed password                 | Y          |
|     CHCOEx_012 - Lost to f/u                                  | Y          |
|     CHCOEx_022 - Lost to f/u                                  | Y          |
|     CHCOEx_024 - Lost to f/u                                  | Y          |
|     CHCOEx_028 - Sustained second conc. before RTP (exclude)  | Y          |
|     CHCOEx_030 - Lost to f/u                                  | Y          |
|     CHCOEx_032 - Entered!                                     | Y          |
|     CHCOEx_034 - Participant changed password                 | Y          |
|     CHCOEx_040 - No fitbit data                               | Y          |
|     CHCOEx_043 - Entered!                                     | Y          |
|     CHCOEx_044 - No fitbit data                               | Y          |
|     CHCOEx_048 - Lost to f/u                                  | Y          |
|     CHCOEx_050 - No fitbit data                               | Y          |
|     CHCOEx_053 - Lost to f/u                                  | Y          |
|     CHCOEx_057 - Lost to f/u                                  | Y          |
|     CHCOEx_058 - Lost to f/u                                  | Y          |
|     CHCOEx_066 - Lost to f/u                                  | Y          |
|     CHCOEx_073 - Lost to f/u                                  | Y          |
|     CHCOEx_089                                                |            |

#### Data decisions to make:
| Task                                                          | Completed? |
| ------------------------------------------------------------- | :--------: |
| Use MRI (~10) and/or MSK (~25) and bike                       | Yes        |
| Run with just these subjects? Or still wait to 1/31?          | Yes        |
| How to address high values for sx_resolution time?            | Cut at 180 |
|     Minimum number of days for monitoring period: 10?         | Y          |
|     Max days: either 28, 31, or ~75th pct of time_sx          | Y          |
| Log transform                                                 | Y          |
|     Maximum number of days for monitoring period: 28?         |            |
|     Compliance threshold:                                     | Yes        |
|          Based on avg days/week over variable monitoring pd.  | Yes        |
|          What cut-off to use? 3/7 vs 4/7                      | 3/7        |
| RHSC 8990 (Doctoral Thesis): Listed as IP                     | Carly      |
|     Summer 2023 (1 credit)                                    | Carly      |
|     Summer 2024 (1 credit)                                    | Carly      |
|     Spring 2024 (2 credit)                                    | Carly      |
|     Summer 2026 (5 credit)                                    | Y          |
| Confirm w/ David all coursework and dissertation credits work | Y          |
| Check if Thesis Advisory Committee needs checked in UCDAcess  |            |
| Check if Research Project Title needs checked in UCDAcess     |            |
| Check batch effects                                           |            |
| Send out email to schedule Defense                            |            |

#### Aim 1:
| Task                                                          | Completed? |
| ------------------------------------------------------------- | :--------: |
| Define primary analytical approach                            |            |
|     Inflection point                                          |            |
|     Cox PH with high vs low MVPA groups                       |            |
|          MVPA cut-point value that best differentiates PSaC   |            |
|     Alignment strategy                                        |            |
|          Cox PH with time-varying MVPA - left truncated       |            |
|          sx_time ~ mvpa_wk1 + mvpa_wk2 + ... (weeks from doi) |            |
|     Joint modeling                                            |            |
|          LinMixedModel for mvpa over time; coxPH over time    |            |
|          Joint model hazard with subject mvpa slope & intercept|           |
| Poisson regression instead of log-transformation              |            |
| Select potential covariates                                   |            |
| Explore alternative PA variables                              |            |
|     Light activity                                            |            |
|     Exercise type (aerobic vs strength, etc.)                 |            |
| Explore alternative research questions                        |            |
|     MVPA and weekly symptoms?                                 |            |
|     Explore barriers to MVPA on weekly surveys                |            |

#### Aim 2:
| Task                                                          | Completed? |
| ------------------------------------------------------------- | :--------: |
| Define primary analytical approach                            |            |
|     Linear mixed effects regression                           |            |
|     Time-varying model? Distributed lag model (DLM)           |            |
|          L1 = 7-days prior to v2, L2 = all days b4 that       |            |
| Select potential covariates                                   |            |
| Explore alternative PA variables                              |            |
|     Light activity                                            |            |
|     Exercise type (aerobic vs strength, etc.)                 |            |
| Explore alternative biomarkers                                |            |
|     N4PA inflamatory markers                                  |            |

#### Aim 3:
| Task                                                          | Completed? |
| ------------------------------------------------------------- | :--------: |
| Define primary analytical approach                            |            |
|     Linear mixed effects regression                           |            |
|          v1, v2, v3 promis scores?                            |            |
|          or just v2 and v3                                    |            |
|     Some causal pathway type of approach                      |            |
|          Mediator/moderator analysis?                         |            |
| Select potential covariates                                   |            |
| Explore alternative PA variables                              |            |
|     Light activity                                            |            |
|     Exercise type (aerobic vs strength, etc.)                 |            |
| Explore alternatives to promis                                |            |

#### Writing:
| Task                                                          | Completed? |
| ------------------------------------------------------------- | :--------: |
| Title page                                                    |            |
| Approval page                                                 |            |
| Abstract                                                      |            |
| Table of Contents                                             |            |
| List of Tables & List of Figures                              |            |
| Introduction                                                  |            |
| CHAPTER I                                                     |            |
|     Intro                                                     |            |
|     Methods                                                   |            |
|     Results                                                   |            |
|     Discussion                                                |            |
| CHAPTER II                                                    |            |
|     Intro                                                     |            |
|     Methods                                                   |            |
|     Results                                                   |            |
|     Discussion                                                |            |
| CHAPTER III                                                   |            |
|     Intro                                                     |            |
|     Methods                                                   |            |
|     Results                                                   |            |
|     Discussion                                                |            |
| Summary                                                       |            |
| Appendix                                                      |            |


#### Presentation:
| Task                                                          | Completed? |
| ------------------------------------------------------------- | :--------: |
| Not here yet...                                               |            |

#### Paperwork/Deadlines:
| Task                                                          | Completed? |
| ------------------------------------------------------------- | :--------: |
| By 01/31 - Download fitabase data                             |            |
| Schedule writing check w/ grad school                         |            |
| Dissertation application forms                                |            |
|     Application for graduation - Between 2/2 and 6/5          |            |
|     Exam Request Form & Biosketch - By 7/6                    |            |
|     Send Thesis Approval Form to committee - By defense day   |            |
|     Submit Thesis Approval to grad school - By 7/31           |            |
|     Submit dissertation to ProQuest - By 7/31                 |            |
|     Final format edits in ProQuest - By 8/7                   |            |
| By 7/17 - Defend!                                             |            |

#### Feedback: 
| Task                                                          | Completed? |
| ------------------------------------------------------------- | :--------: |
| TBD                                                           |            |
