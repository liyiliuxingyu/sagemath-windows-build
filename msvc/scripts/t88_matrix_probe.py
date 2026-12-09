import faulthandler
faulthandler.enable()
from sage.all import *
F = GF(127)
print("F", F, flush=True)
rows = [[F(1),F(0),F(0)],[F(0),F(1),F(0)],[F(0),F(0),F(1)],[F(2),F(3),F(4)]]
try:
    M = MatrixSpace(F, 4, 3)(rows)
    print("M ok", M.dimensions(), flush=True)
except Exception as e:
    print("M EXC", type(e).__name__, e, flush=True)
try:
    M2 = matrix(F, rows)
    print("M2 ok", M2.dimensions(), flush=True)
except Exception as e:
    print("M2 EXC", type(e).__name__, e, flush=True)
# transpose/solve test
A = MatrixSpace(F, 3, 3)([[F(1),F(0),F(0)],[F(0),F(1),F(0)],[F(0),F(0),F(1)]])
print("A", A.dimensions(), flush=True)
b = vector(F, [F(1),F(2),F(3)])
print("solve", A.solve_right(b), flush=True)
