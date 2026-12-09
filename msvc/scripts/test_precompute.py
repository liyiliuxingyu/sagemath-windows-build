from sage.all import *
import inspect
import sage.parallel.use_fork as uf
print("classes:", [n for n in dir(uf) if not n.startswith('_')], flush=True)
print("src has fallback:", 'hasattr(os, "fork")' in inspect.getsource(uf.p_iter_fork.__call__), flush=True)
@cached_function
def oddprime_factors(n):
    return [p for p in range(3, n+1, 2) if n % p == 0]
try:
    oddprime_factors.precompute(range(1, 30), 3)
    print("precompute OK, cache size:", len(oddprime_factors.cache), flush=True)
except BaseException as e:
    import traceback; traceback.print_exc()
    print("precompute FAILED", type(e).__name__, flush=True)
print("DONE", flush=True)
