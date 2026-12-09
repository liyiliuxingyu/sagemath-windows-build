
from sage.interfaces.four_ti_2 import four_ti_2
def tryit(label, fn):
    try: print(label, "->", str(fn())[:150], flush=True)
    except Exception as ex: print(label, "FAILED:", type(ex).__name__, str(ex)[:150], flush=True)
tryit("hilbert", lambda: four_ti_2.hilbert(four_ti_2._magic3x3()))
tryit("graver", lambda: four_ti_2.graver([1,2,3]))
tryit("zsolve", lambda: four_ti_2.zsolve(lat=[[1,2,3],[1,1,1]]))
tryit("qsolve", lambda: four_ti_2.qsolve([[1,2,3],[1,1,1]]))
tryit("rays", lambda: four_ti_2.rays([[1,0,-1],[0,1,-1]]))
tryit("circuits", lambda: four_ti_2.circuits([[1,1,1]]))
tryit("groebner", lambda: four_ti_2.groebner([1,2,3]))
tryit("zbasis", lambda: four_ti_2.zbasis([[1,2,3],[1,1,1]]))
tryit("normalform", lambda: four_ti_2.normalform([[1,0,0]]))
tryit("ppi", lambda: four_ti_2.ppi(3))
print("DONE")
