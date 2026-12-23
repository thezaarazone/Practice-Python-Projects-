import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np


def draw_cat_plot():

    df = pd.read_csv("medical_examination.csv")

    # Calculate BMI and overweight
    bmi = df["weight"] / (df["height"] / 100) ** 2
    df["overweight"] = (bmi > 25).astype(int)

    # Normalize cholesterol and glucose
    df["cholesterol"] = (df["cholesterol"] > 1).astype(int)
    df["gluc"] = (df["gluc"] > 1).astype(int)

    # Create data for plot
    df_cat = pd.melt(
        df,
        id_vars=["cardio"],
        value_vars=["cholesterol", "gluc", "smoke", "alco", "active", "overweight"]
    )

    # Count values
    df_cat = df_cat.groupby(
        ["cardio", "variable", "value"]
    ).size().reset_index(name="total")

    # Draw categorical plot
    fig = sns.catplot(
        data=df_cat,
        x="variable",
        y="total",
        hue="value",
        col="cardio",
        kind="bar"
    )

    return fig.fig


def draw_heat_map():

    df_heat = pd.read_csv("medical_examination.csv")

    # Calculate overweight
    bmi = df_heat["weight"] / (df_heat["height"] / 100) ** 2
    df_heat["overweight"] = (bmi > 25).astype(int)

    # Normalize data
    df_heat["cholesterol"] = (df_heat["cholesterol"] > 1).astype(int)
    df_heat["gluc"] = (df_heat["gluc"] > 1).astype(int)

    # Remove incorrect data
    df_heat = df_heat[
        (df_heat["ap_lo"] <= df_heat["ap_hi"]) &
        (df_heat["height"] >= df_heat["height"].quantile(0.025)) &
        (df_heat["height"] <= df_heat["height"].quantile(0.975)) &
        (df_heat["weight"] >= df_heat["weight"].quantile(0.025)) &
        (df_heat["weight"] <= df_heat["weight"].quantile(0.975))
    ]

    # Calculate correlation
    corr = df_heat.corr()

    # Create mask
    mask = np.triu(corr)

    # Draw heatmap
    fig, ax = plt.subplots(figsize=(12, 10))

    sns.heatmap(
        corr,
        mask=mask,
        annot=True,
        fmt=".1f",
        center=0,
        square=True,
        linewidths=0.5,
        cbar_kws={"shrink": 0.5}
    )

    return fig
