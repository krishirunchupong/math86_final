# Stochastic Drift and Discrete Hedging P\&L in the Black-Scholes Framework
Author: Krittin Hirunchupong & Luis Jerard Salum

## Overview

This project studies the performance of a Black-Scholes delta hedge when the **true stock dynamics differ from the Black-Scholes assumptions**.

The option is priced and hedged using **Black-Scholes**, but the stock price is simulated under a model with **stochastic mean-reverting drift**.

Monte Carlo simulation is used to estimate the **distribution of terminal hedging errors**.

---

## Model

The stock price follows:

> dS_t / S_t = mu_t dt + sigma dW_t

The drift follows a mean-reverting process:

> d mu_t = -kappa (mu_t - mu_bar) dt + eta dZ_t

with correlation:

> corr(dW_t , dZ_t) = rho

Where:

- S_t : stock price  
- mu_t : stochastic drift  
- sigma : stock volatility  
- kappa : drift mean-reversion speed  
- mu_bar : long-run mean of drift  
- eta : drift volatility  
- rho : correlation between stock and drift shocks  

---

## Hedging Strategy

The trader sells one European option and applies a **discrete Black-Scholes delta hedge**.

At each rebalancing time:

> delta = Black-Scholes delta

Portfolio value:

> V = delta * S + bank

The hedge is **self-financing**, meaning all rebalancing costs are taken from the bank account.

Transaction costs can optionally be included:

> cost = lambda * |delta_new - delta_old| * S

Terminal hedging error:

> hedging_error = final_portfolio_value − option_payoff


---

## Module 

### parameters.py

Stores baseline parameters used throughout the project:

- option parameters
- model parameters
- Monte Carlo settings
- transaction cost assumptions

---

### blackScholes.py

Implements Black-Scholes formulas used for:

- option pricing
- delta calculations
- option payoff

These values are used for the hedge even though the true model differs.

---

### simulation.py

Simulates joint paths of:

- stock price S_t
- stochastic drift mu_t

using Monte Carlo under the physical measure.

---

### hedging.py

Implements the **self-financing discrete delta hedge**.

Returns:

- terminal hedging error
- final portfolio value
- option payoff

---

### analytics.py

Computes summary statistics from simulation results:

- mean
- standard deviation
- quantiles
- min / max

Also contains helper functions for running parameter experiments.

---

### plotting.py

Creates visualizations such as:

- hedging error histograms
- parameter sensitivity plots

---

### main.py

Main experiment runner.

Runs:

- baseline simulation
- parameter sensitivity experiments
- hedge frequency experiment
- transaction cost experiment

---

## Run the project

To the run the project:

> pip install numpy matplotlib scipy
> 
> python main.py