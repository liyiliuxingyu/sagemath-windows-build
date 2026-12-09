import faulthandler, sys
faulthandler.dump_traceback_later(40, exit=True)
sys.stderr.write('starting initialize...\n'); sys.stderr.flush()
from sage.libs.gap.util import initialize
initialize()
sys.stderr.write('INIT DONE\n')
