from sage.all import *
R = PolynomialRing(QQ, 'x,y')
x, y = R.gens()
A = x**6 - 2*x**3*y**2 - x**2*y**3 + y**4
B = x**5 - y**2
target = A*B**2
p2 = (x**2+y)*(y**2+x)
ok = 0; strs = set()
for i in range(50):
    s = str(target.factor())
    strs.add(s)
    ok += 1 if "x^5" in s else 0
print("target 50x correct:", ok, "distinct results:", len(strs), flush=True)
print("sample:", list(strs)[0][:120], flush=True)
s2 = str(p2.factor())
print("p2 factor:", s2[:120], flush=True)
# singular interface
R1 = singular.ring(0, '(x,y)', 'dp')
f = singular('9*x^16-18*x^13*y^2-9*x^12*y^3+9*x^10*y^4-18*x^11*y^2+36*x^8*y^4+18*x^7*y^5-18*x^5*y^6+9*x^6*y^4-18*x^3*y^6-9*x^2*y^7+9*y^8')
ok2 = 0; strs2 = set()
for i in range(10):
    s = str(f.factorize())
    strs2.add(s)
    ok2 += 1 if "-x^5+y^2" in s else 0
print("singular factorize 10x correct:", ok2, "distinct:", len(strs2), flush=True)
print("DONE", flush=True)
