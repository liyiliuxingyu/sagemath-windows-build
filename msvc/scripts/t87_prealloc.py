from sage.all import *
from sage.libs.ntl import all as ntl
print("start", flush=True)
c = ntl.ZZ_pContext(ntl.ZZ(17))
print("ctx ok", c, flush=True)
f = ntl.ZZ_pX([1,2,3], c)
print("f ok", f, flush=True)
f.preallocate_space(20)
print("prealloc ok", f, flush=True)
print("DONE", flush=True)
