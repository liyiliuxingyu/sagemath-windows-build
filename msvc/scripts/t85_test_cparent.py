import os
os.environ.setdefault("DOT_SAGE", r"D:\sn\winports\sage-tmp-dot")
from sage.all import *
def test(p):
    try:
        F = GF(p**2, implementation='pari_ffelt')
        print("OK p=%s bits=%d -> %s" % (p, p.bit_length(), F), flush=True)
    except Exception as e:
        print("ERR p bits=%d %s: %s" % (p.bit_length(), type(e).__name__, str(e)[:150]), flush=True)
for p in [2**16+1, 2**32+15, 2**61-1, 2**63-25, 2**64+13, 2**128+51]:
    test(p)
print("DONE", flush=True)
