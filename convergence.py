import bsm_mc

# Converging Monte Carlo call prices
def call_convergence(S,K,t,r,q,o,trials):
    return bsm_mc.bsm_call_mc(S,K,t,r,q,o,trials)

# Converging Monte Carlo put prices
def put_convergence(S,K,t,r,q,o,trials):
    return bsm_mc.bsm_put_mc(S,K,t,r,q,o,trials)
