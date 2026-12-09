from sage.all import *
from sage.libs.ntl import all as ntl
from sage.arith.misc import primitive_root
p = 5
g = primitive_root(p)
print("g", g, flush=True)
G = ntl.ZZ_pX([], ntl.ZZ(p))
print("G ok", G, flush=True)
J = ntl.ZZ_pX([], ntl.ZZ(p))
print("J ok", J, flush=True)
G.preallocate_space((p-1)//2)
print("G prealloc ok", flush=True)
J.preallocate_space((p-1)//2)
print("J prealloc ok", flush=True)
G.setitem_from_int(0, 3)
print("G set ok", G, flush=True)
J.setitem_from_int(0, 0)
print("J set ok", J, flush=True)
prod = G * J
print("mul ok", prod, flush=True)
print("G item", G.getitem_as_int(0), flush=True)
print("DONE", flush=True)
