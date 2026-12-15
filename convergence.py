import bsm_mc

def call_convergence(S,K,t,r,q,o,trials):
    return bsm_mc.bsm_call_mc(S,K,t,r,q,o,trials)

def put_convergence(S,K,t,r,q,o,trials):
    return bsm_mc.bsm_put_mc(S,K,t,r,q,o,trials)