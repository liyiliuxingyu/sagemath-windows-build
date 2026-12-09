import ctypes
from sage.all import *

FLINT = ctypes.CDLL("flint-23.dll")
print("flint loaded", flush=True)

FLINT.fmpq_mpoly_ctx_init.argtypes = [ctypes.c_void_p, ctypes.c_long, ctypes.c_int, ctypes.POINTER(ctypes.c_char_p)]
FLINT.fmpq_mpoly_init.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
FLINT.fmpq_mpoly_set_str_pretty.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.POINTER(ctypes.c_char_p), ctypes.c_void_p]
FLINT.fmpq_mpoly_set_str_pretty.restype = ctypes.c_int
FLINT.fmpq_mpoly_get_str_pretty.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_char_p), ctypes.c_void_p]
FLINT.fmpq_mpoly_get_str_pretty.restype = ctypes.c_void_p
FLINT.fmpq_mpoly_factor_init.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
FLINT.fmpq_mpoly_factor.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p]
FLINT.fmpq_mpoly_factor.restype = ctypes.c_int
FLINT.fmpq_mpoly_factor_length.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
FLINT.fmpq_mpoly_factor_length.restype = ctypes.c_long
FLINT.fmpq_mpoly_factor_get_base.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_long, ctypes.c_void_p]
FLINT.fmpq_mpoly_factor_get_exp_si.argtypes = [ctypes.c_void_p, ctypes.c_long, ctypes.c_void_p]
FLINT.fmpq_mpoly_factor_get_exp_si.restype = ctypes.c_long

names = [b"x", b"y"]
vars_ = (ctypes.c_char_p * 2)(*names)
ctx = ctypes.create_string_buffer(65536)
FLINT.fmpq_mpoly_ctx_init(ctx, 2, 2, vars_)
poly = ctypes.create_string_buffer(65536)
FLINT.fmpq_mpoly_init(poly, ctx)
s = "x^2+y*y"
rc = FLINT.fmpq_mpoly_set_str_pretty(poly, b"x^2+y^2", vars_, ctx)
print("set rc:", rc, flush=True)
ptr = FLINT.fmpq_mpoly_get_str_pretty(poly, vars_, ctx)
print("ptr:", hex(ptr) if ptr else None, flush=True)
if ptr:
    print("text:", ctypes.string_at(ptr).decode(), flush=True)

R = PolynomialRing(QQ, 'x,y')
x, y = R.gens()
p = (x**2+y)*(y**2+x)
ps = str(p).replace(" ", "")
print("poly str:", ps, flush=True)
rc = FLINT.fmpq_mpoly_set_str_pretty(poly, ps.encode(), vars_, ctx)
print("set poly rc:", rc, flush=True)
fac = ctypes.create_string_buffer(65536)
FLINT.fmpq_mpoly_factor_init(fac, ctx)
ok = FLINT.fmpq_mpoly_factor(fac, poly, ctx)
print("factor rc:", ok, flush=True)
n = FLINT.fmpq_mpoly_factor_length(fac, ctx)
print("length:", n, flush=True)
for i in range(n):
    base = ctypes.create_string_buffer(65536)
    FLINT.fmpq_mpoly_init(base, ctx)
    FLINT.fmpq_mpoly_factor_get_base(base, fac, i, ctx)
    bp = FLINT.fmpq_mpoly_get_str_pretty(base, vars_, ctx)
    txt = ctypes.string_at(bp).decode() if bp else "<null>"
    e = FLINT.fmpq_mpoly_factor_get_exp_si(fac, i, ctx)
    print("factor", i, "exp", e, "text", txt, "ptr", hex(bp) if bp else None, flush=True)
print("DONE", flush=True)
