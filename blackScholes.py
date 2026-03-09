# blackScholes.py
# Author: Krittin Hirunchupong
# Purpose: This file stores all the Black-Scholes functions (reused from personal Wilmott project)

import numpy as np
from scipy.stats import norm


#this function is key to ensure we don't divide by 0 at maturity
def _validateTau(tau):
    return np.maximum(np.asarray(tau), 1e-12)


#find the call price using d1 and d2
def bsCallPrice(S, K, r, sigma, tau):
    S = np.asarray(S)
    tau = _validateTau(tau)

    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * tau) / (sigma * np.sqrt(tau))
    d2 = d1 - sigma * np.sqrt(tau)

    return S * norm.cdf(d1) - K * np.exp(-r * tau) * norm.cdf(d2)

#find the put price using d1 and d2
def bsPutPrice(S, K, r, sigma, tau):
    S = np.asarray(S)
    tau = _validateTau(tau)

    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * tau) / (sigma * np.sqrt(tau))
    d2 = d1 - sigma * np.sqrt(tau)

    return K * np.exp(-r * tau) * norm.cdf(-d2) - S * norm.cdf(-d1)

#find the theoretical delta of the call option
def bsCallDelta(S, K, r, sigma, tau):
    S = np.asarray(S)
    tau = _validateTau(tau)

    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * tau) / (sigma * np.sqrt(tau))
    return norm.cdf(d1)

#find the theoretical delta of the put option
def bsPutDelta(S, K, r, sigma, tau):
    return bsCallDelta(S, K, r, sigma, tau) - 1.0

#main function that gives the optionPrice, independent of whether it is a put or call
def optionPrice(S, K, r, sigma, tau, optionType="call"):
    if optionType == "call":
        return bsCallPrice(S, K, r, sigma, tau)
    elif optionType == "put":
        return bsPutPrice(S, K, r, sigma, tau)
    else:
        raise ValueError("optionType must be 'call' or 'put'")

#main function that gives the optionDelta, independent of whether it is a put or call
def optionDelta(S, K, r, sigma, tau, optionType="call"):
    if optionType == "call":
        return bsCallDelta(S, K, r, sigma, tau)
    elif optionType == "put":
        return bsPutDelta(S, K, r, sigma, tau)
    else:
        raise ValueError("optionType must be 'call' or 'put'")

#gives the option payoff at a specific time
def optionPayoff(ST, K, optionType="call"):
    ST = np.asarray(ST)

    if optionType == "call":
        return np.maximum(ST - K, 0.0)
    elif optionType == "put":
        return np.maximum(K - ST, 0.0)
    else:
        raise ValueError("optionType must be 'call' or 'put'")