
from sage.features.four_ti_2 import FourTi2Executable
for n in ["hilbert","markov","graver","qsolve","rays","circuits","groebner"]:
    print(n, FourTi2Executable(n).is_present(), flush=True)
try:
    from sage.interfaces.four_ti_2 import four_ti_2
    print("module instance:", four_ti_2, flush=True)
    print("hilbert:", four_ti_2.hilbert(lat=[[1,2,3],[1,1,1]]), flush=True)
except Exception as ex:
    import traceback; traceback.print_exc()
print("DONE")
