import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

# Fiz essa ponderada junto com o Guilherme monitor, Sara e a Aira

def draw_plot():
    # Read data from file
    df = pd.read_csv("epa-sea-level.csv")

    # Create scatter plot
    plt.scatter(df["Year"], df["CSIRO Adjusted Sea Level"])

    # Create first line of best fit
    res = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])
    years = range (df["Year"].min(), 2051)
    plt.plot(years, res.intercept + res.slope * pd.Series(years))

    # Create second line of best fit
    res_recent = df[df["Year"] >= 2000]
    res_recent = linregress(res_recent["Year"], res_recent["CSIRO Adjusted Sea Level"])
    years_recent = range(2000, 2051)
    plt.plot(years_recent, res_recent.intercept + res_recent.slope * pd.Series(years_recent))

    # Add labels and  title
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.title("Rise in Sea Level")
    plt.legend()

    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig("sea_level_plot.png")
    return plt.gca()