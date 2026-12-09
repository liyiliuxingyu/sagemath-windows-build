from sage.all import *
import traceback
cases = [
    "F = GF(7); R.<x> = PolynomialRing(F); L = R.fraction_field(); L(R(1))/L(R(7))",
    "K = QQ; R.<x> = PolynomialRing(K); L = R.fraction_field(); y = L(x); print(1/y)",
]
for c in cases:
    print("=== case ===", c)
    try:
        exec(c)
    except Exception:
        traceback.print_exc()
