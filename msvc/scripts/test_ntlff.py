import faulthandler; faulthandler.enable()
print('N0', flush=True)
from sage.rings.finite_rings.finite_field_constructor import GF
print('N1', flush=True)
F = GF(2**8, 'b')
print('N2', F, flush=True)
print('N3', F.gen(), flush=True)
