import ctypes
from sage.all import *

FLINT = ctypes.CDLL("flint-23.dll")
libc = ctypes.CDLL("msvcrt")

# signatures
FLINT.fmpq_mpoly_ctx_init.argtypes = [ctypes.c_void_p, ctypes.c_long, ctypes.c_int, ctypes.POINTER(ctypes.c_char_p)]
FLINT.fmpq_mpoly_ctx_clear.argtypes = [ctypes.c_void_p]
FLINT.fmpq_mpoly_init.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
FLINT.fmpq_mpoly_clear.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
FLINT.fmpq_mpoly_set_str_pretty.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.POINTER(ctypes.c_char_p), ctypes.c_void_p]
FLINT.fmpq_mpoly_set_str_pretty.restype = ctypes.c_int
FLINT.fmpq_mpoly_get_str_pretty.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_char_p), ctypes.c_void_p]
FLINT.fmpq_mpoly_get_str_pretty.restype = ctypes.c_void_p
FLINT.fmpq_mpoly_factor_init.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
FLINT.fmpq_mpoly_factor_clear.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
FLINT.fmpq_mpoly_factor.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p]
FLINT.fmpq_mpoly_factor.restype = ctypes.c_int
FLINT.fmpq_mpoly_factor_length.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
FLINT.fmpq_mpoly_factor_length.restype = ctypes.c_long
FLINT.fmpq_mpoly_factor_get_base.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_long, ctypes.c_void_p]
FLINT.fmpq_mpoly_factor_get_exp_si.argtypes = [ctypes.c_void_p, ctypes.c_long, ctypes.c_void_p]
FLINT.fmpq_mpoly_factor_get_exp_si.restype = ctypes.c_long
FLINT.fmpq_mpoly_factor_get_constant_fmpq.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p]
FLINT.fmpq_get_str.argtypes = [ctypes.c_char_p, ctypes.c_int, ctypes.c_void_p]
FLINT.fmpq_get_str.restype = ctypes.c_char_p

class FlintMPolyFactor:
    def __init__(self, varnames):
        self.varnames = varnames
        self.vars = (ctypes.c_char_p * len(varnames))(*[v.encode() for v in varnames])
        self.ctx = ctypes.create_string_buffer(65536)
        FLINT.fmpq_mpoly_ctx_init(self.ctx, len(varnames), 2, self.vars)  # ORD_DEGREVLEX=2
        self.poly = ctypes.create_string_buffer(65536)
        FLINT.fmpq_mpoly_init(self.poly, self.ctx)
        self.fac = ctypes.create_string_buffer(65536)
        FLINT.fmpq_mpoly_factor_init(self.fac, self.ctx)

    def close(self):
        FLINT.fmpq_mpoly_factor_clear(self.fac, self.ctx)
        FLINT.fmpq_mpoly_clear(self.poly, self.ctx)
        FLINT.fmpq_mpoly_ctx_clear(self.ctx)

    def factor(self, poly):
        s = str(poly).replace(" ", "")
        rc = FLINT.fmpq_mpoly_set_str_pretty(self.poly, s.encode(), self.vars, self.ctx)
        if rc != 0:
            raise RuntimeError("set_str_pretty rc=%d for %s" % (rc, s))
        ok = FLINT.fmpq_mpoly_factor(self.fac, self.poly, self.ctx)
        if ok != 1:
            raise RuntimeError("factor rc=%d" % ok)
        n = FLINT.fmpq_mpoly_factor_length(self.fac, self.ctx)
        factors = []
        for i in range(n):
            FLINT.fmpq_mpoly_init(self.poly, self.ctx)  # reuse buffer? no: create temp
            FLINT.fmpq_mpoly_clear(self.poly, self.ctx)
            # use another poly buffer for base
            base = ctypes.create_string_buffer(65536)
            FLINT.fmpq_mpoly_init(base, self.ctx)
            FLINT.fmpq_mpoly_factor_get_base(base, self.fac, i, self.ctx)
            cptr = FLINT.fmpq_mpoly_get_str_pretty(base, self.vars, self.ctx)
            txt = ctypes.string_at(cptr).decode()
            libc.free(ctypes.c_void_p(cptr))
            FLINT.fmpq_mpoly_clear(base, self.ctx)
            e = FLINT.fmpq_mpoly_factor_get_exp_si(self.fac, i, self.ctx)
            factors.append((txt, int(e)))
        cbuf = ctypes.create_string_buffer(64)
        FLINT.fmpq_mpoly_factor_get_constant_fmpq(cbuf, self.fac, self.ctx)
        cstr = FLINT.fmpq_get_str(None, 10, cbuf)
        unit = ctypes.string_at(cstr).decode() if cstr else "1"
        return unit, factors

def test(poly, names):
    fm = FlintMPolyFactor(names)
    try:
        unit, factors = fm.factor(poly)
        print("poly:", str(poly)[:70], flush=True)
        print("  unit:", unit, "factors:", factors, flush=True)
        R = poly.parent()
        # verify
        prod = R(unit) if unit not in ("1", "-1") else R(int(unit))
        for txt, e in factors:
            f = sage_eval(txt, locals={v: R.gen(i) for i, v in enumerate(names)})
            prod *= f**e
        print("  verify:", prod == poly, flush=True)
    finally:
        fm.close()

R = PolynomialRing(QQ, 'x,y')
x, y = R.gens()
A = x**6 - 2*x**3*y**2 - x**2*y**3 + y**4
B = x**5 - y**2
test(A*B**2, ['x','y'])
test((x**2+y)*(y**2+x), ['x','y'])
test((x+1)*(y+1), ['x','y'])
test((x**2+x+1)*(y**2+y+1)*(x+y), ['x','y'])
print("DONE", flush=True)
