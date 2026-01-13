# add in exploratory ploting functions

# a function for plotting the blood data 

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

plt.style.use('seaborn-v0_8-poster')

### Simple histogram
def mj_hist(data, x, x_label, 
            title, path=None, kde=True,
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
