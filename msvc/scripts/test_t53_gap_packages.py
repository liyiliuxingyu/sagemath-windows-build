from sage.libs.gap.libgap import libgap
print("GAP version:", libgap.eval("GAPInfo.Version"), flush=True)
for pkg in ["example", "smallgrp", "atlasrep", "sonata", "format"]:
    try:
        r = libgap.eval('LoadPackage("%s")' % pkg)
        print(pkg, "->", r, flush=True)
    except Exception as e:
        print(pkg, "ERR", str(e)[:120], flush=True)
print("avail:", libgap.eval('TestPackageAvailability("format")'), flush=True)
print("DONE", flush=True)
