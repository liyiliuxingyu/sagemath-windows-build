
"""Inventory of what is NOT available in this native-Windows Sage port."""
import importlib
import os
import traceback

print("=== feature inventory ===", flush=True)
from sage.features.all import all_features

present = []
missing = []
errors = []
nonfunctional = []
seen = set()
for f in all_features():
    if f.name in seen:
        continue
    seen.add(f.name)
    typ = getattr(f, 'type', '?')
    try:
        ok = f.is_present()
    except Exception as e:
        errors.append((f.name, typ, repr(e)[:160]))
        continue
    if ok:
        present.append((f.name, typ))
        try:
            func = f.is_functional()
        except Exception:
            func = True
        if not func:
            nonfunctional.append(f.name)
    else:
        missing.append((f.name, typ))

print("total features:", len(seen), flush=True)
print("present:", len(present), " missing:", len(missing),
      " errors:", len(errors), " nonfunctional:", len(nonfunctional), flush=True)
print("\n=== MISSING FEATURES ===", flush=True)
for n, t in sorted(missing):
    print("  %-42s %s" % (n, t), flush=True)
print("\n=== PRESENT BUT NOT FUNCTIONAL ===", flush=True)
for n in sorted(nonfunctional):
    print("  " + n, flush=True)
print("\n=== DETECTION ERRORS ===", flush=True)
for n, t, e in sorted(errors):
    print("  %-42s %s %s" % (n, t, e), flush=True)

print("\n=== modules marked unavailable in sage/all.py ===", flush=True)
try:
    import sage.all as sa
    for name in sorted(getattr(sa, '_unavailable_modules', [])):
        print("  " + name, flush=True)
except Exception:
    traceback.print_exc()

print("\n=== interface module import probes ===", flush=True)
mods = ['sage.interfaces.gap', 'sage.interfaces.gap3', 'sage.interfaces.maxima',
        'sage.interfaces.maxima_lib', 'sage.interfaces.giac', 'sage.interfaces.fricas',
        'sage.interfaces.mathics', 'sage.interfaces.kenzo', 'sage.interfaces.rubik',
        'sage.interfaces.sagespawn', 'sage.interfaces.process', 'sage.interfaces.magma',
        'sage.interfaces.mathematica', 'sage.interfaces.maple', 'sage.interfaces.mupad',
        'sage.interfaces.qepcad', 'sage.interfaces.axiom', 'sage.interfaces.singular',
        'sage.interfaces.gfan', 'sage.interfaces.latte', 'sage.interfaces.tachyon',
        'sage.interfaces.four_ti_2', 'sage.libs.gap.libgap', 'sage.libs.gap.element']
for m in mods:
    try:
        importlib.import_module(m)
        print("  OK    " + m, flush=True)
    except Exception as e:
        print("  FAIL  %-40s %s" % (m, type(e).__name__ + ": " + str(e)[:100]), flush=True)

print("\n=== installed spkgs (env/var/lib/sage/installed) ===", flush=True)
env = os.environ.get('SAGE_LOCAL') or os.path.abspath(os.path.join(os.path.dirname(__file__)))
inst = os.path.join(env, 'var', 'lib', 'sage', 'installed')
if os.path.isdir(inst):
    names = sorted(os.listdir(inst))
    print("count:", len(names), flush=True)
    print("  " + " ".join(names), flush=True)
else:
    print("installed dir missing:", inst, flush=True)

print("\nDONE", flush=True)
