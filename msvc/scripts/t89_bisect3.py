import faulthandler
faulthandler.enable()
from sage.libs.gap.libgap import libgap
libgap.LoadPackage("Gauss")
def step(name, code):
    print("STEP:", name, flush=True)
    r = libgap.eval(code)
    print("  ->", r, flush=True)
    return r
step("M", "M := [[0,0,0,1,0],[0,1,1,1,1],[1,1,1,1,0]] * One( GF(2) )")
step("DisplayM", "Display(M)")
step("EchelonMatM", "EchelonMat(M)")
step("SM", "SM := SparseMatrix(M)")
step("DisplaySM", "Display(SM)")
step("IsSparse", "IsSparseMatrix(SM)")
step("EchelonMatSM", "EchelonMat(SM)")
step("DisplayVectors", "Display(last.vectors)")
step("SM8", "SM := SparseMatrix( [[7,4,5],[0,0,6],[0,4,4]] * One( Integers mod 8 ) )")
step("DisplaySM8", "Display(SM)")
print("DONE", flush=True)
