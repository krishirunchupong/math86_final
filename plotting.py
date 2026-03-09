# plotting.py
# Author: Krittin Hirunchupong
# Purpose: This file handles all the graphs such as histograms and other plots

import matplotlib.pyplot as plt

#this function plots the histogram based on given variables
def plotHistogram(data, title="Histogram", xlabel="Value", bins=100):
    plt.figure(figsize=(9, 5))
    plt.hist(data, bins=bins, density=True)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel("Density")
    plt.tight_layout()
    plt.show()

#this function plot a specific metric against a given parameter
def plotMetricVsParameter(results, paramName, metricName, title=None):
    x = [row[paramName] for row in results]
    y = [row[metricName] for row in results]

    plt.figure(figsize=(8, 5))
    plt.plot(x, y, marker="o")
    plt.xlabel(paramName)
    plt.ylabel(metricName)
    plt.title(title if title is not None else f"{metricName} vs {paramName}")
    plt.tight_layout()
    plt.show()


def plotMultipleMetrics(results, paramName, metricNames):
    for metric in metricNames:
        plotMetricVsParameter(results, paramName, metric)