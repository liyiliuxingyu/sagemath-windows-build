## 73. Final status snapshot (2026-12-06)

### Final verification
FINAL_VERIFY.log (from sage.all import *):
var/expand/factor/integral/matrix_det/finite_field/graph all work;
maxima_lib works (2, (x-1)(x+1)); ecl_eval 42; conpty_available True.
maxima_lib import ordering was fixed (import sage.functions.other at the top of
maxima_lib.py) so that sage.calculus.all no longer fails during import - this
restored the upstream-style "from sage.all import *" experience (var, integral,
etc.).
Note: the import takes about 4 minutes (240-270 s) in this port, mostly due to
Maxima loading and the large optional import graph.

### T20 PDF driver
Still running: 7 of 111 manuals built so far (skipping/failing de/tutorial).

### Task board
31 of 34 completed.  T02/T03/T28 blocked (see BLOCKED_REPORT.md).

### Final report
FINAL_REPORT.md summarises the board status, what works, key fixes, remaining
blockers, environment paths and documents.
