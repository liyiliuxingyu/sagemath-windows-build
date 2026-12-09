import time
from sage.all import *
x = var('x')
t0 = time.time()
for i in range(50):
    e = ((x+1)**5).expand()
    d = diff(x**4 + 3*x, x)
    s = sin(x).subs(x=1).n()
    g = gamma(6)
    b = bessel_J(1, 2).n()
    z = zeta(2)
    assert str(e) == 'x^5 + 5*x^4 + 10*x^3 + 10*x^2 + 5*x + 1', e
print("50 symbolic rounds ok in %.2fs" % (time.time()-t0), flush=True)
# maxima_lib sanity
from sage.interfaces.maxima_lib import maxima_lib
print("maxima_lib:", maxima_lib('2+2'), flush=True)
print("DONE", flush=True)
