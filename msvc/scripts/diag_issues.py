import traceback
print('=== integrate ===', flush=True)
try:
    import sage.all as sage
    x = sage.var('x')
    from sage.calculus.functional import integrate
    print('integrate result:', integrate(x**2, x), flush=True)
except Exception:
    traceback.print_exc()
print('=== limit ===', flush=True)
try:
    from sage.calculus.calculus import limit
    import sage.all as sage
    x = sage.var('x')
    print('limit result:', limit((1+1/x)**x, x, sage.infinity), flush=True)
except Exception:
    traceback.print_exc()
print('=== radical ===', flush=True)
try:
    from sage.rings.rational_field import QQ
    R = QQ['x,y']; x,y = R.gens()
    I = R.ideal([x**2+y**2-1, x*y-1])
    print('GB:', I.groebner_basis(), flush=True)
    print('radical:', I.radical(), flush=True)
except Exception:
    traceback.print_exc()
print('=== bessel ===', flush=True)
try:
    import sage.all as sage
    b = sage.bessel_J(1, 2)
    print('bessel:', b, flush=True)
    print('n:', b.n(), flush=True)
except Exception:
    traceback.print_exc()
