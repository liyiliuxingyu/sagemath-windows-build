import faulthandler
faulthandler.enable()
from sage.all import SymmetricGroup
from sage.libs.gap.libgap import libgap
print("simple list:", flush=True)
l = libgap.eval("[1,2,3]")
print("list", l, flush=True)
a = l[0]
print("a", a, flush=True)
print("nested list", flush=True)
ll = libgap.eval("[[1],[2,3]]")
print("ll", ll, flush=True)
b = ll[0]
print("b", b, flush=True)
print("perm list", flush=True)
p = libgap.eval("[PermList([2,1,3])]")
print("p", p, flush=True)
c = p[0]
print("c", c, flush=True)
print("DONE", flush=True)
