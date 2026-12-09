import re, time
from sage.all import *
R1 = singular.ring(0, '(x,y)', 'dp')
f = singular('9*x^16-18*x**13*y**2-9*x**12*y**3+9*x**10*y**4-18*x**11*y**2+36*x**8*y**4+18*x**7*y**5-18*x**5*y**6+9*x**6*y**4-18*x**3*y**6-9*x**2*y**7+9*y**8')
cs = singular.eval('charstr(basering)')
print("charstr:", repr(cs), "->", int(cs.split(',',1)[0]), flush=True)
ok = 0; t0=time.time()
for i in range(10):
    tries = 0
    F = singular.function_call('factorize', [f], {})
    while tries < 24 and len(re.findall(r'_\[', str(F))) <= 2:
        tries += 1
        F = singular.function_call('factorize', [f], {})
    txt = str(F)
    good = "-x^5+y^2" in txt
    ok += 1 if good else 0
    print(i, "tries:", tries, "OK" if good else "WRONG", flush=True)
print("loop success:", ok, "/10", "secs", round(time.time()-t0,2), flush=True)
print("DONE", flush=True)
