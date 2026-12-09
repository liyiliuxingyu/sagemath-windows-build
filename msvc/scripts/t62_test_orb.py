from sage.libs.gap.libgap import libgap
def ev(code):
    try:
        r = libgap.eval(code)
        print(code, "=>", repr(r)[:200], flush=True)
    except Exception as e:
        print(code, "ERR", type(e).__name__, str(e)[:300], flush=True)
ev('LoadPackage("orb")')
ev('LoadPackage("atlasrep")')
for pkg in ["example", "orb", "atlasrep"]:
    ev('LoadPackage("%s")' % pkg)
print("DONE", flush=True)
