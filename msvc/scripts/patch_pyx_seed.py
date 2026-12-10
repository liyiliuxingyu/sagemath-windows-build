p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\rings\polynomial\multi_polynomial_libsingular.pyx"
t = open(p, encoding="utf-8").read()
anchor = "from sage.structure.element cimport Element\n"
helper = '''
# [local native-Windows port] Deterministic seeding of factory's global RNG.
# The factory RandomGenerator/FLINTrandom are seeded from time(0) by default,
# which makes multivariate factorization over QQ nondeterministic (and often
# wrong) in this port.  factoryseed() is exported by libSingular.dll.
_factory_seed_fn = None
_factory_seed_failed = False


def _factory_seed(seed):
    """Seed factory's RNG (native-Windows port; no-op elsewhere)."""
    global _factory_seed_fn, _factory_seed_failed
    import sys
    if _factory_seed_failed or sys.platform != "win32":
        return False
    if _factory_seed_fn is None:
        try:
            import ctypes
            _lib = ctypes.CDLL("libSingular.dll")
            _fn = getattr(_lib, "?factoryseed@@YAXH@Z")
            _fn.argtypes = [ctypes.c_int]
            _fn.restype = None
            _factory_seed_fn = _fn
        except Exception:
            _factory_seed_failed = True
            return False
    try:
        _factory_seed_fn(int(seed) & 0x7FFFFFFF)
        return True
    except Exception:
        _factory_seed_failed = True
        return False

'''
if "_factory_seed_fn" in t:
    print("already patched")
else:
    if anchor not in t:
        print("anchor not found")
    else:
        t = t.replace(anchor, anchor + helper, 1)
        old = """            while True:
                start_catch_error()
                try:
                    sig_on()
                    I = singclap_factorize(p_Copy(self._poly, _ring), &iv, 0, _ring)"""
        new = """            while True:
                start_catch_error()
                # deterministic seed sweep: factory's RNG is time-seeded by
                # default and factorization is nondeterministic in this port
                _factory_seed(_nfac_tries + 1)
                try:
                    sig_on()
                    I = singclap_factorize(p_Copy(self._poly, _ring), &iv, 0, _ring)"""
        if old not in t:
            print("factor loop pattern not found")
        else:
            t = t.replace(old, new, 1)
            open(p, "w", encoding="utf-8", newline="\n").write(t)
            print("pyx patched")
