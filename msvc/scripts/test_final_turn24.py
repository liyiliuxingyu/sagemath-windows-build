
from sage.all import GF, MatrixSpace, graphs
F = GF(2**8, 'a')
A = MatrixSpace(F, 3, 3)([1,2,3,4,5,6,7,8,9])
print("gf2e type:", type(A).__name__, "det:", A.det(), "rank:", A.rank())
print("cliquer:", graphs.PetersenGraph().clique_number(), graphs.PetersenGraph().chromatic_number())
from sage.graphs import bliss
print("bliss:", bliss.canonical_form(graphs.PetersenGraph())[:2])
print("OK")
