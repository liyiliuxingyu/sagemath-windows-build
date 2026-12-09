from sage.all import *
R1 = singular.ring(0, '(x,y)', 'dp')
f = singular('9*x^16-18*x**13*y**2-9*x**12*y**3+9*x**10*y**4-18*x**11*y**2+36*x**8*y**4+18*x**7*y**5-18*x**5*y**6+9*x**6*y**4-18*x**3*y**6-9*x**2*y**7+9*y**8')
ok = 0
for i in range(10):
    F = f.factorize()
    s = str(F)
    got = ("x^6" in s and "-x^5" in s)
    ok += 1 if got else 0
    print(i, "OK" if got else "WRONG", s.replace(chr(10), " | ")[:160], flush=True)
print("correct:", ok, "/10", flush=True)
print("DONE", flush=True)
