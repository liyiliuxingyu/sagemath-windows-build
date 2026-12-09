import sys, faulthandler
faulthandler.enable()
mods = [
"sage.structure.all","sage.cpython.all","sage.misc.all","sage.doctest.all",
"sage.repl.all","sage.typeset.all","sage.libs.all","sage.data_structures.all",
"sage.rings.all","sage.arith.all","sage.matrix.all","sage.symbolic.all",
"sage.modules.all","sage.monoids.all","sage.algebras.all","sage.modular.all",
"sage.sat.all","sage.schemes.all","sage.graphs.all","sage.groups.all",
]
for m in mods:
    print("IMPORT", m, flush=True)
    try:
        __import__(m, fromlist=['*'])
        print("OK", m, flush=True)
    except BaseException as e:
        print("FAIL", m, type(e).__name__, str(e)[:200], flush=True)
print("ALL DONE", flush=True)
