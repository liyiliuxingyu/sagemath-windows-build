from sage.all import *
print("simple factor:", (x2 := None), flush=True)
R = PolynomialRing(QQ, 'x'); x = R.gen()
print("univar:", (x**2-1).factor(), flush=True)
R2 = PolynomialRing(QQ, 'x,y'); a,b = R2.gens()
print("bivar:", (a**2-b**2).factor(), flush=True)
print("sing factorize:", singular('x^2-y^2').factorize(), flush=True)
print("DONE", flush=True)
