import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read the data
    df = pd.read_csv("epa-sea-level.csv")

    # Create scatter plot
    plt.scatter(df["Year"], df["CSIRO Adjusted Sea Level"])

    # First line of best fit (1880 to 2050)
    slope, intercept, r, p, se = linregress(
        df["Year"], df["CSIRO Adjusted Sea Level"]
    )

    years = range(1880, 2051)
    sea_levels = [slope * year + intercept for year in years]

    plt.plot(years, sea_levels)

    # Second line of best fit (2000 to 2050)
    recent_df = df[df["Year"] >= 2000]

    slope, intercept, r, p, se = linregress(
        recent_df["Year"], recent_df["CSIRO Adjusted Sea Level"]
    )

    years = range(2000, 2051)
    sea_levels = [slope * year + intercept for year in years]

    plt.plot(years, sea_levels)

    # Labels and title
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.title("Rise in Sea Level")

    # Save the plot
    plt.savefig("sea_level_plot.png")

    return plt.gca()
