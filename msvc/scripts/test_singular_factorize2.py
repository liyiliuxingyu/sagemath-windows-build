import re
from sage.all import *
R1 = singular.ring(0, '(x,y)', 'dp')
f = singular('9*x^16-18*x**13*y**2-9*x**12*y**3+9*x**10*y**4-18*x**11*y**2+36*x**8*y**4+18*x**7*y**5-18*x**5*y**6+9*x**6*y**4-18*x**3*y**6-9*x**2*y**7+9*y**8')
s = singular
print("char eval:", repr(singular.eval('char')), flush=True)
ok = 0
for i in range(30):
    F = singular.function_call('factorize', [f], {})
    txt = str(F)
    if "-x^5+y^2" in txt:
        ok += 1
print("raw function_call 30 tries success:", ok, flush=True)
ok2 = 0
for i in range(10):
    F = f.factorize()
    txt = str(F)
    if "-x^5+y^2" in txt:
        ok2 += 1
print("method f.factorize 10 tries success:", ok2, flush=True)
print("method attr:", f.factorize.__func__.__qualname__, flush=True)
print("DONE", flush=True)
