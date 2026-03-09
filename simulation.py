# simulation.py
# Author: Krittin Hirunchupong
# Purpose: Simulates the stock and drift under our model 'P'

import numpy as np


def simulatePathsUnderP(S0, mu0, T, nSteps, nPaths, sigma, kappa, muBar, eta, rho, seed=None, useExponentialScheme=True):

    #generate a random number, this is the "seed"
    random = np.random.default_rng(seed)
    #length of each timestep
    dt = T / nSteps
    sqrtDt = np.sqrt(dt)

    #create a time grid
    times = np.linspace(0.0, T, nSteps + 1)

    #fill up the array to allow for Monte Carlo simulation
    S = np.zeros((nPaths, nSteps + 1))
    mu = np.zeros((nPaths, nSteps + 1))

    #set initial value at time 0
    S[:, 0] = S0
    mu[:, 0] = mu0

    #loop through and simulate forward one tiem step at a time
    for i in range(nSteps):
        #generate two independent standard normal vectors
        z1 = random.standard_normal(nPaths)
        z2 = random.standard_normal(nPaths)

        #brownian increment for stock shock
        dW = sqrtDt * z1
        dZ = sqrtDt * (rho * z1 + np.sqrt(1.0 - rho**2) * z2)

        #update the drift process mu_t using Euler for Ornstein-Uhlenback process
        #this is: dmu_t = -kappa(mu_t - muBar) dt + eta dZ_t
        mu[:, i + 1] = (
            mu[:, i]
            + (-kappa * (mu[:, i] - muBar)) * dt
            + eta * dZ
        )
        #udpate the stock price
        if useExponentialScheme:
            S[:, i + 1] = S[:, i] * np.exp(
                (mu[:, i] - 0.5 * sigma**2) * dt + sigma * dW
            )
        else:
            S[:, i + 1] = S[:, i] * (1.0 + mu[:, i] * dt + sigma * dW)
            S[:, i + 1] = np.maximum(S[:, i + 1], 1e-12)

    return times, S, mu