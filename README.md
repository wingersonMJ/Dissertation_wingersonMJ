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
| Use MRI (~10) and/or MSK (~25) subjects for Aim 1 as well?    |            |
| Run with just these subjects? Or still wait to 1/31?          |            |
| How to address high values for sx_resolution time?            |            |
| Blood Outliers: Log transform, Windsorize, or LOQ Limiter?    |            |
|      Check for batch effect, time effects, etc.               |            |
| Weekly surveys: +7 days from sx_resolution?                   |            |
| Adjusting MVPA vlaues - divide by 10 early so its all x10?    |            |
| Fitbit Compliance:                                            |            |
|     >= 600 min wear time?                                     |            |
|     Minimum number of days for monitoring period: 10?         |            |
|     Maximum number of days for monitoring period: 28?         |            |
|     Compliance threshold:                                     |            |
|          Based on avg days/week over variable monitoring pd.  |            |
|          What cut-off to use? 3/7 vs 4/7                      |            |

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

#### Feedback: 
| Task                                                          | Completed? |
| ------------------------------------------------------------- | :--------: |
| TBD                                                           |            |
