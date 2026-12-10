import re

P = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\rings\polynomial\multi_polynomial_libsingular.pyx"
t = open(P, encoding="utf-8").read()

if "_flint_factor_qq" in t:
    print("already patched")
    raise SystemExit(0)

anchor = '''    try:
        _factory_seed_fn(int(seed) & 0x7FFFFFFF)
        return True
    except Exception:
        _factory_seed_failed = True
        return False

'''
helper = '''
# [local native-Windows port] Multivariate factorization over QQ through FLINT.
# FLINT 3.5 provides fmpq_mpoly_factor; factory (used by Singular) can fail for
# some bivariate polynomials in this port, so we use FLINT as a fallback.
_flint_lib = None


def _flint_load():
    global _flint_lib
    if _flint_lib is None:
        import ctypes
        lib = ctypes.CDLL("flint-23.dll")
        lib.fmpq_mpoly_ctx_init.argtypes = [ctypes.c_void_p, ctypes.c_long,
                                            ctypes.c_int, ctypes.POINTER(ctypes.c_char_p)]
        lib.fmpq_mpoly_ctx_clear.argtypes = [ctypes.c_void_p]
        lib.fmpq_mpoly_init.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
        lib.fmpq_mpoly_clear.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
        lib.fmpq_mpoly_set_str_pretty.argtypes = [ctypes.c_void_p, ctypes.c_char_p,
                                                  ctypes.POINTER(ctypes.c_char_p), ctypes.c_void_p]
        lib.fmpq_mpoly_set_str_pretty.restype = ctypes.c_int
        lib.fmpq_mpoly_get_str_pretty.argtypes = [ctypes.c_void_p,
                                                  ctypes.POINTER(ctypes.c_char_p), ctypes.c_void_p]
        lib.fmpq_mpoly_get_str_pretty.restype = ctypes.c_void_p
        lib.fmpq_mpoly_factor_init.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
        lib.fmpq_mpoly_factor_clear.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
        lib.fmpq_mpoly_factor.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p]
        lib.fmpq_mpoly_factor.restype = ctypes.c_int
        lib.fmpq_mpoly_factor_length.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
        lib.fmpq_mpoly_factor_length.restype = ctypes.c_long
        lib.fmpq_mpoly_factor_get_base.argtypes = [ctypes.c_void_p, ctypes.c_void_p,
                                                   ctypes.c_long, ctypes.c_void_p]
        lib.fmpq_mpoly_factor_get_exp_si.argtypes = [ctypes.c_void_p, ctypes.c_long, ctypes.c_void_p]
        lib.fmpq_mpoly_factor_get_exp_si.restype = ctypes.c_long
        lib.fmpq_mpoly_factor_get_constant_fmpq.argtypes = [ctypes.c_void_p, ctypes.c_void_p,
                                                            ctypes.c_void_p]
        lib.fmpq_get_str.argtypes = [ctypes.c_char_p, ctypes.c_int, ctypes.c_void_p]
        lib.fmpq_get_str.restype = ctypes.c_char_p
        try:
            lib.flint_free.argtypes = [ctypes.c_void_p]
            lib.flint_free.restype = None
        except AttributeError:
            pass
        _flint_lib = lib
    return _flint_lib


def _flint_free_ptr(lib, ptr):
    try:
        lib.flint_free(ctypes.c_void_p(ptr))
    except Exception:
        pass


def _flint_factor_qq(poly):
    """Factor poly over QQ with FLINT; return (unit, [(factor, exp), ...]) or None."""
    import ctypes
    from sage.misc.sage_eval import sage_eval
    from sage.rings.rational_field import QQ

    parent = poly.parent()
    names = list(parent.variable_names())
    if len(names) < 2 or parent.base_ring() is not QQ:
        return None

    text = str(poly).replace(" ", "")
    if "\n" in text or not text:
        return None

    lib = _flint_load()
    vars_ = (ctypes.c_char_p * len(names))(*[n.encode() for n in names])
    ctx = ctypes.create_string_buffer(65536)
    poly_buf = ctypes.create_string_buffer(65536)
    fac_buf = ctypes.create_string_buffer(65536)
    lib.fmpq_mpoly_ctx_init(ctx, len(names), 2, vars_)   # ORD_DEGREVLEX = 2
    try:
        lib.fmpq_mpoly_init(poly_buf, ctx)
        rc = lib.fmpq_mpoly_set_str_pretty(poly_buf, text.encode(), vars_, ctx)
        if rc != 0:
            return None
        lib.fmpq_mpoly_factor_init(fac_buf, ctx)
        try:
            ok = lib.fmpq_mpoly_factor(fac_buf, poly_buf, ctx)
            if ok != 1:
                return None
            n = lib.fmpq_mpoly_factor_length(fac_buf, ctx)
            gens = parent.gens()
            loc = {name: gen for name, gen in zip(names, gens)}
            factors = []
            for i in range(n):
                base = ctypes.create_string_buffer(65536)
                lib.fmpq_mpoly_init(base, ctx)
                try:
                    lib.fmpq_mpoly_factor_get_base(base, fac_buf, i, ctx)
                    cptr = lib.fmpq_mpoly_get_str_pretty(base, vars_, ctx)
                    if not cptr:
                        return None
                    txt = ctypes.string_at(cptr).decode()
                    _flint_free_ptr(lib, cptr)
                    e = int(lib.fmpq_mpoly_factor_get_exp_si(fac_buf, i, ctx))
                    f = sage_eval(txt, locals=loc)
                    if f.parent() is not parent:
                        f = parent(f)
                    factors.append((f, e))
                finally:
                    lib.fmpq_mpoly_clear(base, ctx)
            cbuf = ctypes.create_string_buffer(64)
            lib.fmpq_mpoly_factor_get_constant_fmpq(cbuf, fac_buf, ctx)
            uptr = lib.fmpq_get_str(None, 10, cbuf)
            if not uptr:
                return None
            unit = parent.base_ring()(ctypes.string_at(uptr).decode())
            prod = parent(unit)
            for f, e in factors:
                prod *= parent(f) ** e
            if prod != poly:
                return None
            return unit, factors
        finally:
            lib.fmpq_mpoly_factor_clear(fac_buf, ctx)
    finally:
        lib.fmpq_mpoly_clear(poly_buf, ctx)
        lib.fmpq_mpoly_ctx_clear(ctx)

'''
if anchor not in t:
    print("anchor not found")
    raise SystemExit(1)
t = t.replace(anchor, anchor + helper, 1)

old = '''                id_Delete(&I, _ring)
                I = NULL

            ivv = iv.ivGetVec()'''
new = '''                id_Delete(&I, _ring)
                I = NULL

            # [local native-Windows port] factory's algorithm fails for some
            # bivariate inputs; use FLINT's multivariate factorization then.
            if (I.ncols <= 2 and parent.ngens() > 1
                    and parent._base.characteristic() == 0
                    and parent._base is QQ):
                try:
                    _flint_res = _flint_factor_qq(self)
                except Exception:
                    _flint_res = None
                if _flint_res is not None:
                    _u, _facs = _flint_res
                    if len(_facs) > 1:
                        _F = Factorization([(f, e) for f, e in _facs], unit=_u)
                        _F.sort()
                        return _F

            ivv = iv.ivGetVec()'''
if old not in t:
    print("factor fallback anchor not found")
    raise SystemExit(1)
t = t.replace(old, new, 1)
open(P, "w", encoding="utf-8", newline="\n").write(t)
print("pyx FLINT fallback patched")
