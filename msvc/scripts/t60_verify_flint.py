from sage.all import *
R = PolynomialRing(QQ, 'x,y')
x, y = R.gens()
A = x**6 - 2*x**3*y**2 - x**2*y**3 + y**4
B = x**5 - y**2
target = A*B**2
p2 = (x**2+y)*(y**2+x)
p3 = (x**3+2*y)*(x*y+3)*(x+y)
ok = 0; strs = set()
for i in range(50):
    s = str(target.factor())
    strs.add(s)
    ok += 1 if "x^5" in s else 0
print("target 50x correct:", ok, "distinct:", len(strs), flush=True)
for name, p in [("p2", p2), ("p3", p3), ("(x+1)(y+1)", (x+1)*(y+1)), ("9AB2", 9*target)]:
    f = p.factor()
    print(name, "->", str(f)[:130], flush=True)
    prod = f.expand()
    print("   expand==poly:", prod == p, flush=True)
# random products
import random
random.seed(1)
bad = 0
for i in range(10):
    fs = [R.random_element(degree=1) for _ in range(2)]
    q = fs[0]*fs[1]
    f = q.factor()
    if len(list(f)) < 2:
        bad += 1
print("random products not factored:", bad, "/10", flush=True)
print("DONE", flush=True)
