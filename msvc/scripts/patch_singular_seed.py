p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\interfaces\singular.py"
t = open(p, encoding="utf-8").read()
anchor = "from sage.structure.sequence import Sequence_generic\n"
helper = '''
# [local native-Windows port] Deterministic seeding of factory's global random
# generator.  Without an explicit seed the generator is seeded from time(0);
# multivariate factorization over QQ then becomes nondeterministic (and often
# fails) in this port.  factoryseed() is exported by libSingular.dll.
_factory_seed_fn = None
_factory_seed_failed = False


def _factory_seed(seed):
    """Seed factory's RNG (native-Windows port; no-op elsewhere)."""
    global _factory_seed_fn, _factory_seed_failed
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
    t = t.replace(anchor, anchor + helper, 1)
    old = """        F = self.parent().function_call('factorize', [self] + list(args), kwds)
        if characteristic == 0:
            tries = 0
            while tries < 24 and len(re.findall(r'_\\[', str(F))) <= 2:
                tries += 1
                F = self.parent().function_call('factorize', [self] + list(args), kwds)
        return F"""
    new = """        if characteristic == 0:
            _factory_seed(1)
        F = self.parent().function_call('factorize', [self] + list(args), kwds)
        if characteristic == 0:
            tries = 0
            while tries < 24 and len(re.findall(r'_\\[', str(F))) <= 2:
                tries += 1
                # deterministic seed sweep instead of relying on time(0)
                _factory_seed(tries + 1)
                F = self.parent().function_call('factorize', [self] + list(args), kwds)
        return F"""
    if old not in t:
        print("factorize pattern not found")
    else:
        t = t.replace(old, new, 1)
        open(p, "w", encoding="utf-8", newline="\n").write(t)
        print("singular.py patched")
