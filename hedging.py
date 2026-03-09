# hedging.py
# Author: Krittin Hirunchupong
# Purpose: This file contains the self-financing discrete hedging functions

#import libraries
import numpy as np
from blackScholes import optionPrice, optionDelta, optionPayoff

#this function handles the hedging logic and returns hedging error, terminal portfolio, and payoff
def hedgeShortOptionDiscrete(SPaths, K, r, sigma, T, optionType="call", transactionCost=0.0):
    
    nPaths, nNodes = SPaths.shape
    #number of rebalancing periods
    nSteps = nNodes - 1
    dt = T / nSteps
    #intial stock prices (this is the first column)
    S0 = SPaths[:, 0]
    #time to maturity is at t=0
    tau0 = T

    #BS option price and delta at t=0
    premium0 = optionPrice(S0, K, r, sigma, tau0, optionType=optionType)
    delta = optionDelta(S0, K, r, sigma, tau0, optionType=optionType)

    #initialize bank account balance after setting up the hedge
    bank = premium0 - delta * S0

    #loop through each rebalancing date
    for i in range(1, nSteps):
        #the account is growing at the risk free rate
        bank = bank * np.exp(r * dt)

        Si = SPaths[:, i]
        taui = T - i * dt

        portfolioValue = delta * Si + bank

        #compute the new hedge ratio
        newDelta = optionDelta(Si, K, r, sigma, taui, optionType=optionType)
        tc = transactionCost * np.abs(newDelta - delta) * Si
        #update the bank and the delta values
        bank = portfolioValue - newDelta * Si - tc
        delta = newDelta

    #this is the final time step: we then grow the account one last time
    bank = bank * np.exp(r * dt)
    #stors the stock price at maturity
    ST = SPaths[:, -1]

    #final values and statistics
    terminalPortfolio = delta * ST + bank
    payoff = optionPayoff(ST, K, optionType=optionType)
    hedgingError = terminalPortfolio - payoff

    return hedgingError, terminalPortfolio, payoff