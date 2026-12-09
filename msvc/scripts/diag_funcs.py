from sage.functions.other import gamma, factorial, ceil, floor
print('other ok')
try:
    from sage.functions.special import zeta, erf
    print('special ok')
except Exception as e:
    print('special err', e)
try:
    from sage.functions.bessel import bessel_J
    print('bessel ok', bessel_J(1,2).n())
except Exception as e:
    print('bessel err', e)
try:
    from sage.functions.min_max import max_symbolic, min_symbolic
    print('minmax ok')
except Exception as e:
    print('minmax err', e)
