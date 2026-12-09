import faulthandler
faulthandler.enable()
from sage.libs.gap.libgap import libgap
libgap.LoadPackage("Gauss")
def step(name, code):
    print("STEP:", name, flush=True)
    r = libgap.eval(code)
    print(r, flush=True)
step("M", "M := [[0,0,0,1,0],[0,1,1,1,1],[1,1,1,1,0]] * One( GF(2) )")
step("EchelonMatM", "EchelonMat(M)")
step("SM", "SM := SparseMatrix(M)")
step("EchelonMatSM", "EchelonMat(SM)")
step("DisplaySM8", "SM8 := SparseMatrix( [[7,4,5],[0,0,6],[0,4,4]] * One( Integers mod 8 ) )")
step("DisplaySM8", "Display(SM8)")
print("DONE", flush=True)
