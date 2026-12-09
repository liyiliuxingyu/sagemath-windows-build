import faulthandler
faulthandler.enable()
from sage.all import *
print("start", flush=True)
R = PolynomialRing(GF(127), 'x')
x = R.gen()
print("minpoly_mod:", (x**5 - 3).minpoly_mod(x**3 + 5*x - 1), flush=True)
for K, F in [(GF(101**2), GF(101)), (GF(11).extension(2, names=('z',)), GF(11)), (GF(101**2, 'a', implementation='givaro'), GF(101))]:
    z = K.gen()
    print("minpoly_over:", z.minpoly_over(F), flush=True)
print("power minpoly:", (GF(101**2).gen()**100).minpoly_over(GF(101)), flush=True)
n = next_prime(10**101)*next_prime(10**100)
print("huge n bits:", n.nbits(), flush=True)
try:
    Rhuge = PolynomialRing(Zmod(n), 'x')
    print("huge ring ok", Rhuge, flush=True)
except Exception as e:
    print("huge ring EXC:", type(e).__name__, str(e)[:100], flush=True)
Fq = GF(11)
A = PolynomialRing(Fq, 'T')
K = Fq.extension(2, names=('z',))
z = K.gen()
from sage.rings.function_field.drinfeld_modules.drinfeld_module import DrinfeldModule
phi = DrinfeldModule(A, [z, 0, 0, 1])
print("DrinfeldModule ok:", phi, flush=True)
print("DONE", flush=True)
