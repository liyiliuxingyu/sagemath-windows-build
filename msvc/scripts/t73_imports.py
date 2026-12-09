import faulthandler, sys, traceback
faulthandler.enable()
from sage.all import *
mods = ["sage.rings.complex_double","sage.rings.complex_mpfr","sage.rings.complex_mpc","sage.matrix.matrix2","sage.rings.function_field.drinfeld_modules.drinfeld_module","sage.rings.function_field.drinfeld_modules.drinfeld_module_finite","sage.rings.invariants.invariant_theory"]
for m in mods:
    print('IMPORT', m, flush=True)
    try:
        __import__(m)
        print('  ok', flush=True)
    except Exception as e:
        print('  EXC', type(e).__name__, str(e)[:200], flush=True)
print('DONE', flush=True)