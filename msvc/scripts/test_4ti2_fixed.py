
from sage.interfaces.four_ti_2 import four_ti_2
print("hilbert:", four_ti_2.hilbert(four_ti_2._magic3x3()), flush=True)
print("graver:", four_ti_2.graver([1,2,3]), flush=True)
print("zsolve:", four_ti_2.zsolve(lat=[[1,2,3],[1,1,1]]), flush=True)
print("DONE")
