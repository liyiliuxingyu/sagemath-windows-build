
from sage.all import *
import subprocess, tempfile, os
from sage.rings.polynomial.msolve import _run_msolve
from sage.features.msolve import msolve

print("abs:", msolve().absolute_filename())
R = PolynomialRing(GF(101), 2, order='lex', names=('x','y'))
x, y = R.gens()
I = Ideal([x**2 - y, y**2 - x])
print("GF out:", repr(_run_msolve(I, ["-g","2"]))[:300])

R2 = PolynomialRing(QQ, 2, order='lex', names=('x','y'))
x, y = R2.gens()
I2 = Ideal([x*y - 1, (x-2)**2 + (y-1)**2 - 1])
try:
    out = _run_msolve(I2, ["-g","2"])
    print("QQ out:", repr(out)[:300])
except subprocess.CalledProcessError as e:
    print("QQ failed rc:", e.returncode)
    print("stdout:", repr(e.stdout))
    print("stderr:", repr(e.stderr))
