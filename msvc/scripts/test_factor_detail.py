from sage.all import *
R = PolynomialRing(QQ, 'x,y')
x, y = R.gens()
p1 = x**2 - y**2
p2 = 9*x**16 - 18*x**13*y**2 - 9*x**12*y**3 + 9*x**10*y**4 - 18*x**11*y**2 + 36*x**8*y**4 + 18*x**7*y**5 - 18*x**5*y**6 + 9*x**6*y**4 - 18*x**3*y**6 - 9*x**2*y**7 + 9*y**8
A = x**6 - 2*x**3*y**2 - x**2*y**3 + y**4
B = x**5 - y**2
print("p1 factor repr:", repr(p1.factor()), flush=True)
print("p1 factor str:", str(p1.factor()), flush=True)
print("expr_AB2:", str((A*B**2).factor()), flush=True)
print("expr_9AB2:", str((9*A*B**2).factor()), flush=True)
print("p2 == 9*A*B^2:", p2 == 9*A*B**2, flush=True)
print("p2 factor:", str(p2.factor()), flush=True)
print("p2 factor list:", list(p2.factor()), flush=True)
print("p2 factor len:", len(p2.factor()), flush=True)
print("DONE", flush=True)
