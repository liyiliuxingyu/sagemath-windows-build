import faulthandler
faulthandler.enable()
from sage.all import pari
for p in ["2^61-1", "2^64+13", "2^128+51"]:
    print("== ffinit p =", p, flush=True)
    try:
        T = pari("ffinit(%s, 2)" % p)
        print("ffinit ok:", str(T)[:80], flush=True)
        g = pari("ffgen(ffinit(%s, 2))" % p)
        print("ffgen ok:", str(g)[:80], flush=True)
    except Exception as e:
        print("EXC", type(e).__name__, str(e)[:200], flush=True)
print("DONE", flush=True)
