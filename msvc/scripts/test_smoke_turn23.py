
import time
t0 = time.time()
from sage.all import *
print("import time: %.1fs" % (time.time()-t0))
print("integrate:", integrate(x**2, x), "|", integrate(exp(-x**2), x, 0, oo))
print("QuadraticField:", QuadraticField(5))
t = QQ['t'].gen()
print("roots(AA):", (t**2-5).roots(AA))
print("Partitions:", Partitions(4).list())
print("matrix:", Matrix(QQ, [[1,2],[3,4]]).det())
print("latex:", latex(x**2))
print("graph:", Graph({1:[2,3]}).num_edges())
print("oo:", oo)
print("ALL OK")
