from sage.misc.cython import cython
try:
    m = cython("cpdef test_funct(x): return -x")
    print("CYTHON OK", m, flush=True)
except BaseException as e:
    import traceback
    traceback.print_exc()
    print("CYTHON FAILED", type(e).__name__, flush=True)
