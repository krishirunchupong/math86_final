# analytics.py
# Author: Krittin Hirunchupong
# Purpose: This file handles summary statistics from experiments

import numpy as np

#this function compute the statistics for an array of values
def summarizeDistribution(x, name="distribution"):
    x = np.asarray(x)

    return {
        "name": name,
        "mean": float(np.mean(x)),
        "std": float(np.std(x, ddof=1)),
        "median": float(np.median(x)),
        #these are the percentile values
        "p01": float(np.quantile(x, 0.01)),
        "p05": float(np.quantile(x, 0.05)),
        "p95": float(np.quantile(x, 0.95)),
        "p99": float(np.quantile(x, 0.99)),
        "min": float(np.min(x)),
        "max": float(np.max(x)),
    }


def printSummary(stats):
    print(f"\nSummary for {stats['name']}:")
    for key, value in stats.items():
        if key != "name":
            print(f"{key:>8}: {value: .6f}")

#this is a loop that varies one parameter at a time. For this experiemnt we are changing kappa, eta, and rho.
#for each of the parameters, the function copy the initial baseline, replaces, and simulate sotkc price under P.
def compareParameterValues(
    paramName,
    paramValues,
    baseParams,
    simulationFunc,
    hedgeFunc,
    summaryNamePrefix=""
):

    results = []

    for value in paramValues:
        params = baseParams.copy()
        params[paramName] = value

        _, SPaths, _ = simulationFunc(
            S0=params["S0"],
            mu0=params["mu0"],
            T=params["T"],
            nSteps=params["nSteps"],
            nPaths=params["nPaths"],
            sigma=params["sigma"],
            kappa=params["kappa"],
            muBar=params["muBar"],
            eta=params["eta"],
            rho=params["rho"],
            seed=params["seed"],
        )

        hedgingError, _, _ = hedgeFunc(
            SPaths=SPaths,
            K=params["K"],
            r=params["r"],
            sigma=params["sigma"],
            T=params["T"],
            optionType=params["optionType"],
            transactionCost=params["transactionCost"],
        )

        stats = summarizeDistribution(
            hedgingError,
            name=f"{summaryNamePrefix}{paramName}={value}"
        )
        stats[paramName] = value
        results.append(stats)

    return results