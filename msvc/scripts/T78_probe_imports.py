import traceback, warnings
def check(label, fn):
    try:
        r = fn()
        print(label, '->', 'OK', repr(r)[:200])
        return True
    except Exception as e:
        print(label, '->', 'FAIL', type(e).__name__, str(e)[:300])
        return False

check('import ptyprocess', lambda: __import__('ptyprocess').__version__ if hasattr(__import__('ptyprocess'),'__version__') else 'imported')
check('import rpy2', lambda: __import__('rpy2').__version__)
check('from rpy2 import robjects', lambda: __import__('rpy2.robjects', fromlist=['robjects']).__name__)
check('import mathics', lambda: getattr(__import__('mathics'), '__version__', 'imported'))
check('mathics.session.MathicsSession', lambda: __import__('mathics.session', fromlist=['MathicsSession']).MathicsSession)

# Sage feature probes
check('sage.features.standard ptyprocess', lambda: __import__('sage.features.standard', fromlist=['x']) and None)
from sage.features.standard import all_features as std_feats
for f in std_feats():
    if f.name in ('ptyprocess','rpy2'):
        r = f.is_present()
        print('FEATURE', f.name, bool(r), r.reason)
from sage.features.internal_interfaces import Mathics as M, Regina as R
for f in (M, R):
    r = f.is_present()
    print('FEATURE', f.name, bool(r), r.reason)

# Sage interface functional test
try:
    from sage.interfaces.mathics import Mathics as MathicsIface
    m = MathicsIface()
    print('sage.interfaces.mathics functional:', m('2+3'))
    m.quit()
except Exception as e:
    print('sage.interfaces.mathics -> FAIL', type(e).__name__, str(e)[:400])
