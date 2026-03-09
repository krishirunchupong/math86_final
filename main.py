# main.py
# Author: Krittin Hirunchupong
# Purpose: Run the whole experiment

from parameters import BASE_PARAMS
from simulation import simulatePathsUnderP
from hedging import hedgeShortOptionDiscrete
from analytics import summarizeDistribution, printSummary, compareParameterValues
from plotting import plotHistogram, plotMetricVsParameter
import numpy as np


def runBaselineExperiment():
    #use the paramenters we set in parameters.py
    params = BASE_PARAMS.copy()

    #using 'P' we simulate the stock and drift paths
    times, SPaths, muPaths = simulatePathsUnderP(S0=params["S0"], mu0=params["mu0"], T=params["T"], nSteps=params["nSteps"], nPaths=params["nPaths"], sigma=params["sigma"], kappa=params["kappa"], muBar=params["muBar"], eta=params["eta"], rho=params["rho"], seed=params["seed"],)

    #run discrete delta hedge on the simulate stock path
    hedgingError, terminalPortfolio, payoff = hedgeShortOptionDiscrete(SPaths=SPaths, K=params["K"], r=params["r"], sigma=params["sigma"], T=params["T"], optionType=params["optionType"], transactionCost=params["transactionCost"],)

    #compute the statistics
    stats = summarizeDistribution(hedgingError, name="Baseline Hedging Error")
    printSummary(stats)
    #graph the results out
    plotHistogram(hedgingError, title="Distribution of Terminal Hedging Error", xlabel="Hedging Error", bins=120,)

    return times, SPaths, muPaths, hedgingError, stats

#this function shows how changing kappa affects hedging error
def runKappaExperiment():
    #again, we use the same parameters that we set before
    params = BASE_PARAMS.copy()
    #kappa values to test, larger the kappa the faster the reversion
    kappaValues = np.linspace(0.1, 8, 50)

    #run the experiment on each kappa
    results = compareParameterValues(
        paramName="kappa",
        paramValues=kappaValues,
        baseParams=params,
        simulationFunc=simulatePathsUnderP,
        hedgeFunc=hedgeShortOptionDiscrete,
        summaryNamePrefix="Experiment: "
    )

    for row in results:
        printSummary(row)

    #plot mean hedging error for each kappa value
    plotMetricVsParameter(
        results,
        paramName="kappa",
        metricName="mean",
        title="Mean Hedging Error vs kappa"
    )

    #plot the standard deviation of error for each kappa
    plotMetricVsParameter(
        results,
        paramName="kappa",
        metricName="std",
        title="Std. Dev. of Hedging Error vs kappa"
    )
    return results

#this function shows how changing Eta (or volatility of the drift) affects hedging error
def runEtaExperiment():
    params = BASE_PARAMS.copy()
    etaValues = np.linspace(0.02, 0.20, 50)

    results = compareParameterValues(
        paramName="eta",
        paramValues=etaValues,
        baseParams=params,
        simulationFunc=simulatePathsUnderP,
        hedgeFunc=hedgeShortOptionDiscrete,
        summaryNamePrefix="Experiment: "
    )

    for row in results:
        printSummary(row)

    plotMetricVsParameter(
        results,
        paramName="eta",
        metricName="mean",
        title="Mean Hedging Error vs eta"
    )

    plotMetricVsParameter(
        results,
        paramName="eta",
        metricName="std",
        title="Std. Dev. of Hedging Error vs eta"
    )

    return results

#this function shows how changing rho (correlation between stock shock and drift shock) affects hedging error
def runRhoExperiment():
    params = BASE_PARAMS.copy()
    rhoValues = np.round(np.linspace(-0.8, 0.8, 50), 3)

    results = compareParameterValues(
        paramName="rho",
        paramValues=rhoValues,
        baseParams=params,
        simulationFunc=simulatePathsUnderP,
        hedgeFunc=hedgeShortOptionDiscrete,
        summaryNamePrefix="Experiment: "
    )

    for row in results:
        printSummary(row)

    plotMetricVsParameter(
        results,
        paramName="rho",
        metricName="mean",
        title="Mean Hedging Error vs rho"
    )

    plotMetricVsParameter(
        results,
        paramName="rho",
        metricName="std",
        title="Std. Dev. of Hedging Error vs rho"
    )

    return results

#this function shows how hedging frequency affects hedging performance
def runHedgeFrequencyExperiment():
    base = BASE_PARAMS.copy()
    stepValues = [
    4, 6, 8, 10, 12,
    16, 20, 26, 36, 52,
    78, 104, 156, 208, 252,
    350, 500, 750, 1000, 1500
    ]
    results = []

    for nSteps in stepValues:
        params = base.copy()
        params["nSteps"] = nSteps

        _, SPaths, _ = simulatePathsUnderP(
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

        hedgingError, _, _ = hedgeShortOptionDiscrete(
            SPaths=SPaths,
            K=params["K"],
            r=params["r"],
            sigma=params["sigma"],
            T=params["T"],
            optionType=params["optionType"],
            transactionCost=params["transactionCost"],
        )

        stats = summarizeDistribution(hedgingError, name=f"nSteps={nSteps}")
        stats["nSteps"] = nSteps
        results.append(stats)

    for row in results:
        printSummary(row)

    plotMetricVsParameter(
        results,
        paramName="nSteps",
        metricName="std",
        title="Std. Dev. of Hedging Error vs Hedge Frequency"
    )

    return results

#this function shows how transaction cost affect hedging performance
def runTransactionCostExperiment():
    base = BASE_PARAMS.copy()
    transactionCosts = [
    0.0000, 0.0001, 0.0002, 0.0003, 0.0004,
    0.0005, 0.0007, 0.0009, 0.0011, 0.0013,
    0.0015, 0.0018, 0.0021, 0.0025, 0.0030,
    0.0035, 0.0040, 0.0045, 0.0050, 0.0060
    ]
    results = []

    for tc in transactionCosts:
        params = base.copy()
        params["transactionCost"] = tc

        _, SPaths, _ = simulatePathsUnderP(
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

        hedgingError, _, _ = hedgeShortOptionDiscrete(
            SPaths=SPaths,
            K=params["K"],
            r=params["r"],
            sigma=params["sigma"],
            T=params["T"],
            optionType=params["optionType"],
            transactionCost=params["transactionCost"],
        )

        stats = summarizeDistribution(hedgingError, name=f"transactionCost={tc}")
        stats["transactionCost"] = tc
        results.append(stats)

    for row in results:
        printSummary(row)

    plotMetricVsParameter(
        results,
        paramName="transactionCost",
        metricName="mean",
        title="Mean Hedging Error vs Transaction Cost"
    )

    plotMetricVsParameter(
        results,
        paramName="transactionCost",
        metricName="std",
        title="Std. Dev. of Hedging Error vs Transaction Cost"
    )

    return results


if __name__ == "__main__":
    print("Running baseline experiment...")
    runBaselineExperiment()

    print("\nRunning kappa experiment...")
    runKappaExperiment()

    print("\nRunning eta experiment...")
    runEtaExperiment()

    print("\nRunning rho experiment...")
    runRhoExperiment()

    print("\nRunning hedge frequency experiment...")
    runHedgeFrequencyExperiment()

    print("\nRunning transaction cost experiment...")
    runTransactionCostExperiment()