import faulthandler
faulthandler.enable()
from sage.all import *
def step(s):
    print("STEP", s, flush=True)
for q in [4, 8, 9, 16, 64]:
    try:
        F = GF(q)
        step("GF(%d) ok" % q)
        m = matrix(F, 2, [F(1), F.gen(), F(0), F(1)])
        k = m.left_kernel()
        step("GF(%d) kernel %s" % (q, k))
    except Exception as e:
        print("ERR GF(%d)" % q, type(e).__name__, str(e)[:120], flush=True)
step("all done")
