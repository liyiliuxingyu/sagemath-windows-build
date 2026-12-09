import faulthandler
faulthandler.enable()
import sys
from sage.all import *
F = GF(4)
g = F.gen(); e = F(1)
m = matrix(F, [[e, g], [F(0), e]])
op = sys.argv[1] if len(sys.argv) > 1 else "all"
print("type", type(m), "op", op, flush=True)
if op == "entry":
    print("entry", m[0, 1], flush=True)
elif op == "list":
    print("list", m.list(), flush=True)
elif op == "transpose":
    print("transpose", m.transpose(), flush=True)
elif op == "echelon":
    print("echelon", m.echelon_form(), flush=True)
elif op == "mul":
    print("mul", m * m, flush=True)
elif op == "add":
    print("add", m + m, flush=True)
elif op == "det":
    print("det", m.det(), flush=True)
elif op == "rank":
    print("rank", m.rank(), flush=True)
print("DONE", flush=True)
