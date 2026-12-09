from sage.all import *
R = PolynomialRing(QQ, 'x,y')
x, y = R.gens()
A = x**6 - 2*x**3*y**2 - x**2*y**3 + y**4
B = x**5 - y**2
g = A*B**2
print("factor:", g.factor(), flush=True)
print("gap test:", flush=True)
print("DONE", flush=True)
