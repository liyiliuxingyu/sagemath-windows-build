import sys
from sage.all import libgap
name = sys.argv[1]
try:
    r = libgap.eval(name)
    print(name, "OK:", str(r)[:120], flush=True)
except BaseException as e:
    print(name, "raised:", type(e).__name__, str(e)[:200], flush=True)
print("DONE", flush=True)
