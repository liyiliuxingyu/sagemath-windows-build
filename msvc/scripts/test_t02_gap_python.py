import sys, traceback
print("step: import sage.all", flush=True)
import sage.all
print("sage.all OK", flush=True)
from sage.libs.gap.libgap import libgap
print("libgap imported", flush=True)
x = libgap(1 + 2)
print("computed x", flush=True)
for name, fn in [("str", lambda: str(x)), ("repr", lambda: repr(x)), ("eval String", lambda: libgap.eval("String(3)"))]:
    try:
        r = fn()
        print(name, "OK ->", r, flush=True)
    except BaseException as e:
        print(name, "FAILED:", type(e).__name__, e, flush=True)
try:
    print("display:", x, flush=True)
except BaseException as e:
    print("display FAILED:", type(e).__name__, e, flush=True)
print("DONE", flush=True)
