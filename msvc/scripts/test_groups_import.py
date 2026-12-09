import sys, faulthandler
faulthandler.enable()
steps = [
 "sage.groups.pari_group",
 "sage.groups.matrix_gps.all",
 "sage.groups.abelian_gps.all",
 "sage.groups.perm_gps.all",
 "sage.groups.generic",
 "sage.groups.additive_abelian.all",
]
for m in steps:
    print("IMPORT", m, flush=True)
    try:
        __import__(m, fromlist=['*'])
        print("OK", m, flush=True)
    except BaseException as e:
        print("FAIL", m, type(e).__name__, str(e)[:300], flush=True)
print("DONE", flush=True)
