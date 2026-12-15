# Performance may vary depending on time of day and strength of internet connection

# Custom modules
import bsm
import bsm_mc
from convergence import call_convergence,put_convergence
import greeks

# Regular modules
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import yfinance as yf

# Obtains relevant ticker and current price
ticker=input('\nPlease enter the ticker for the stock on Yahoo Finance you would like an option for?  ')
data=yf.download(ticker,period='1y',multi_level_index=False)
S=round(float(data['Close'].tail(1).to_numpy()[0]),2) 

# Obtains stock data and dividend yield
tick=yf.Ticker(ticker)
try:
    q=tick.info['dividendYield']/100
except KeyError:
    q=0

# Calculates historic annualised volatility
df=pd.DataFrame(data)
df['log_returns']=np.log(df['Close']/df['Close'].shift(1))
o=df['log_returns'].std()*252**.5

# Obatains the strike price, time to maturity and risk free interest rate
K=float(input(f'The current price of {ticker} is {S}.\nWhat strike price would you like?    '))
t=float(input(f'How long, as a decimal in years, would you like to hold your {ticker} option for?   '))
r=float(input(f'Enter the risk free interest rate of the currency {ticker} is denominated in as a decimal   '))

# Calculates Black-Scholes inputs
d1=(np.log(S/K)+t*(r-q+.5*o**2))/(o*t**.5)
d2=d1-o*t**.5

# Calculates greek values
option_call_delta=greeks.Call_Delta(q,t,d1).round(5)
option_put_delta=greeks.Put_Delta(q,t,d1).round(5)
option_gamma=greeks.Gamma(S,q,t,o,d1).round(5)
option_call_theta=greeks.Call_Theta(S,K,t,r,q,o,d1,d2).round(5)
option_put_theta=greeks.Put_Theta(S,K,t,r,q,o,d1,d2).round(5)
option_vega=greeks.Vega(S,q,t,d1).round(5)
option_call_rho=greeks.Call_Rho(K,t,r,d2).round(5)
option_put_rho=greeks.Put_Rho(K,t,r,d2).round(5)

# Calculates Black-Scholes values, Monte Carlo simulated values and their difference
call_price=bsm.Call(S,K,t,r,q,o).round(2)
put_price=bsm.Put(S,K,t,r,q,o).round(2)
simulated_call_price=bsm_mc.bsm_call_mc(S,K,t,r,q,o,5000000).round(2)
simulated_put_price=bsm_mc.bsm_put_mc(S,K,t,r,q,o,5000000).round(2)
call_discrepancy=(100*np.abs(call_price-simulated_call_price)/call_price).round(3)
put_discrepancy=(100*np.abs(put_price-simulated_put_price)/put_price).round(3)

# Prints out results
print(f'\n\nCall Price: {call_price}\nMonte Carlo simulated call price: {simulated_call_price}')
print(f'Call price discrepancy: {call_discrepancy}%\n')
print(f'Put Price: {put_price}\nMonte Carlo simulated put price: {simulated_put_price}')
print(f'Put price discrepancy: {put_discrepancy}%\n')

# Prints out greek values
print(f'Deltas:\nCall: {option_call_delta}  Put: {option_put_delta}')
print(f'Gamma:\n{option_gamma}')
print(f'Thetas:\nCall: {option_call_theta}  Put: {option_put_theta}')
print(f'Vega:\n{option_vega}')
print(f'Rhos:\nCall: {option_call_rho}  Put: {option_put_rho}\n')

# Number of Monte Carlo simulations to be run
trial_values=[10,20,50,100,200,500,1000,2000,5000,10000,20000,50000,100000,200000,500000,1000000]
x_len=[]
for i in range(len(trial_values)):
    x_len.append(i)

# Monte Carlo simulations with varying numbers of trials
call_sims=[]
put_sims=[]
for i in trial_values:
    call_sims.append(round(float(call_convergence(S,K,t,r,q,o,i)),2))
    put_sims.append(round(float(put_convergence(S,K,t,r,q,o,i)),2))

# Plot of the convergence of the Monte Carlo simulated values to the Black-Scholes values
plt.figure(figsize=(12,5))
plt.plot(x_len,call_sims,label='Monte Carlo Call Price')
plt.plot(x_len,put_sims,label='Monte Carlo Put Price')
plt.plot([0,x_len[-1]],[call_price,call_price],label='Black Scholes Call Price')
plt.plot([0,x_len[-1]],[put_price,put_price],label='Black Scholes Put Price')
plt.xlabel('Monte Carlo Simulation Intervals')
plt.ylabel('Option Price')
plt.title('Monte Carlo Simulation Convergence')
plt.legend()
plt.show()
