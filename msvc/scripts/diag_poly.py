import subprocess, sys
code_tmpl = '''
import faulthandler; faulthandler.enable()
from sage.rings.finite_rings.finite_field_constructor import GF
from sage.rings.polynomial.polynomial_ring_constructor import PolynomialRing
F = GF({p})
kw = {kw}
R = PolynomialRing(F, 'x', **kw)
print('RING OK', R)
print('GEN OK', R.gen())
'''
cases = [
    ('GF2 generic', 2, "{'implementation':'generic'}"),
    ('GF2 NTL', 2, "{'implementation':'NTL'}"),
    ('GF2 FLINT', 2, "{'implementation':'FLINT'}"),
    ('GF7 default', 7, '{}'),
    ('QQ default', None, '{}'),
]
for name, p, kw in cases:
    if p is None:
        code = "import faulthandler; faulthandler.enable()\nfrom sage.rings.rational_field import QQ\nfrom sage.rings.polynomial.polynomial_ring_constructor import PolynomialRing\nR = PolynomialRing(QQ, 'x')\nprint('RING OK', R)\nprint('GEN OK', R.gen())\n"
    else:
        code = code_tmpl.format(p=p, kw=kw)
    r = subprocess.run([sys.executable, '-u', '-c', code], capture_output=True, text=True)
    print(name, 'rc=', r.returncode)
    print('  out:', (r.stdout or '').strip().replace('\n', ' | ')[:200])
    err = (r.stderr or '').strip().splitlines()
    print('  err:', (err[-1] if err else '')[:200])
