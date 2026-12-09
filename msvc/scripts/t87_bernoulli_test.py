import time
from sage.all import *
from sage.rings.bernoulli_mod_p import bernoulli_mod_p, verify_bernoulli_mod_p
for p in [3, 5, 7, 37, 1009]:
    t0 = time.time()
    data = bernoulli_mod_p(p)
    ok = verify_bernoulli_mod_p(data)
    ref = [int(bernoulli(n) % p) for n in range(0, p - 1, 2)]
    print(p, "ok=", ok, "match_ref=", data == ref, "secs=", round(time.time()-t0, 3), flush=True)
print("large:", flush=True)
t0 = time.time()
data = bernoulli_mod_p(20011)
print("p=20011 len", len(data), "verify", verify_bernoulli_mod_p(data), "secs", round(time.time()-t0, 2), flush=True)
print("DONE", flush=True)
