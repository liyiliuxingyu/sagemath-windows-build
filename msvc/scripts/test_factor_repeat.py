from sage.all import *
R = PolynomialRing(QQ, 'x,y')
x, y = R.gens()
A = x**6 - 2*x**3*y**2 - x**2*y**3 + y**4
B = x**5 - y**2
g = A*B**2
print("default order:", R.term_order(), flush=True)
for i in range(3):
    f = g.factor()
    print("run", i, len(f), str(f)[:120], flush=True)
print("proof False:", str(g.factor(proof=False))[:120], flush=True)
Rd = PolynomialRing(QQ, 'x,y', order='degrevlex')
xd, yd = Rd.gens()
gd = (xd**6 - 2*xd**3*yd**2 - xd**2*yd**3 + yd**4)*(xd**5 - yd**2)**2
print("degrevlex:", str(gd.factor())[:150], flush=True)
print("DONE", flush=True)
