import numpy as np

# Monte Carlo simulated call price
def bsm_call_mc(S,K,t,r,q,o,num):
    z=np.random.standard_normal(num)
    St=S*np.exp(t*(r-q-.5*o**2)+o*t**.5*z)
    payoff=np.maximum(St-K,0)
    call_price=np.exp(-r*t)*np.mean(payoff)
    return call_price

# Monte Carlo simulated put price
def bsm_put_mc(S,K,t,r,q,o,num):
    z=np.random.standard_normal(num)
    St=S*np.exp(t*(r-q-.5*o**2)+o*t**.5*z)
    payoff=np.maximum(K-St,0)
    put_price=np.exp(-r*t)*np.mean(payoff)
    return put_price
