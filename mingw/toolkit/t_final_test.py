from sage.all import *
import fpylll, ppl, cvxopt, shutil, subprocess
from sage.libs.gap.libgap import libgap
print('GAP_ORDER', SymmetricGroup(4).order())
print('GAP_LIST', SymmetricGroup(4).list()[:4])
print('GAP_SGS', len(SymmetricGroup(4).strong_generating_system(implementation='gap')))
print('GAP_CC', len(SymmetricGroup(4).conjugacy_classes()))
print('GAP_CHAR', SymmetricGroup(4).character_table().nrows())
print('GAP_TRANS', TransitiveGroup(5,2))
print('GAP_PKG', libgap.eval('LoadPackage("atlasrep")'))
print('FPYLLL', fpylll.__version__)
print('PPL', ppl.__name__)
print('CVXOPT', cvxopt.__version__)
from sage.features.gfan import GfanExecutable
for c in [None,'version','bases','buchberger','groebnercone','initialforms','homogenize','fancommonrefinement']:
    print('GFAN', c, GfanExecutable(c).is_present())
p=shutil.which('gfan_bases'); r=subprocess.run([p],input='Q[x,y]{x^2-y,x^3-y^2}',capture_output=True,text=True); print('GFAN_BASES_RC', r.returncode, r.stdout.splitlines()[:2])
print('FACTOR', factor(123456))
x = var("x")
print('SOLVE', solve(x**2-1, x))
print('MAXIMA', maxima('1+1'))
print('DONE')
