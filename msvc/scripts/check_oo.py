
mods = [
 ("sage.rings.infinity", ["oo","infinity","minus_infinity","unsigned_infinity"]),
 ("sage.symbolic.constants", ["oo","infinity"]),
 ("sage.symbolic.ring", ["oo"]),
 ("sage.rings.all", ["oo"]),
 ("sage.all", ["oo"]),
 ("sage.sets.real_set", ["oo"]),
]
import importlib
for mod, names in mods:
    try:
        m = importlib.import_module(mod)
        for n in names:
            print(mod, n, "->", hasattr(m, n))
    except Exception as e:
        print(mod, "IMPORT FAIL:", type(e).__name__, str(e)[:100])
# check actual value
try:
    from sage.rings.infinity import oo
    print("value from infinity:", oo, type(oo))
except Exception as e:
    print("infinity oo fail:", e)
try:
    import sage.rings.infinity as I
    print("dir oo:", [x for x in dir(I) if "oo" in x.lower()])
except Exception as e:
    print(e)
