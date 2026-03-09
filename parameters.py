# parameters.py
# Author: Krittin Hirunchupong
# Purpose: Stores all the baseline parameters for the model and tests

BASE_PARAMS = {
    #option parameters
    "S0": 100.0,
    "K": 100.0,
    "T": 1.0,
    "r": 0.02,
    "sigma": 0.20,
    "optionType": "call",

    #drfit parameters
    "mu0": 0.08,
    "muBar": 0.06,
    "kappa": 3.0,
    "eta": 0.10,
    "rho": -0.3,

    #monte carlo parameters
    "nPaths": 50000,
    "nSteps": 252,
    "seed": 42,

    #simulated transaction cost
    "transactionCost": 0.0,
}