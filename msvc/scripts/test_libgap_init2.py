import faulthandler, sys
faulthandler.dump_traceback_later(90, exit=True)
sys.stderr.write('importing libgap...\n'); sys.stderr.flush()
from sage.libs.gap.libgap import libgap
sys.stderr.write('imported, evaluating...\n'); sys.stderr.flush()
print('RESULT', libgap(1+2))
sys.stderr.write('DONE\n')
