import sage.all as sage
x = sage.var('x')
print('gamma:', sage.gamma(5), flush=True)
print('series:', sage.sin(x).series(x, 4), flush=True)
print('zeta:', sage.zeta(2), flush=True)
print('sin:', sage.sin(x).subs(x=1).n(), flush=True)
