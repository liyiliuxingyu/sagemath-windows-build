print('H0', flush=True)
import sage.all as sage
from sage.rings.finite_rings.finite_field_constructor import GF
F = GF(2**8, 'b'); b = F.gen()
print('H1 field:', F, flush=True)
R = sage.PolynomialRing(F, 'u,v')
u,v = R.gens()
print('H2 ring:', R, flush=True)
I = R.ideal([u**2 + b*u*v + v**2 + 1, u*v + b])
print('H3 ideal:', I, flush=True)
print('H4 GB:', I.groebner_basis(), flush=True)
print('H5 factor:', (u**2 + b*u + 1).factor(), flush=True)
print('H6 OK', flush=True)
