from sage.all import *
import time
R = PolynomialRing(QQ, 'x,y')
x, y = R.gens()
A = x**6 - 2*x**3*y**2 - x**2*y**3 + y**4
B = x**5 - y**2
target = A*B**2
p2 = (x**2+y)*(y**2+x)
ok = 0; strs = set()
t0 = time.time()
for i in range(50):
    s = str(target.factor())
    strs.add(s)
    ok += 1 if "x^5" in s else 0
print("target 50x correct:", ok, "distinct:", len(strs), "secs:", round(time.time()-t0,2), flush=True)
for name, p in [("p2", p2), ("(x+1)(y+1)", (x+1)*(y+1)), ("irreducible", x**6 - 2*x**3*y**2 - x**2*y**3 + y**4)]:
    t0 = time.time()
    f = p.factor()
    print(name, "->", str(f)[:110], "secs", round(time.time()-t0,3), flush=True)
print("DONE", flush=True)
