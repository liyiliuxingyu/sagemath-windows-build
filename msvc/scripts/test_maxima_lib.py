import sage.all
from sage.interfaces.maxima_lib import maxima
print("maxima imported")
print("eval:", maxima(1+1))
print("factor:", maxima("factor(x^2-1)"))
print("simplify:", maxima("simplify(sin(x)^2+cos(x)^2)"))
print("MAXIMA_T05_OK")
