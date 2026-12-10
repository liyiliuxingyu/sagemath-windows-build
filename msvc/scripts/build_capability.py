import glob
import importlib
import json
import os
import time

t0 = time.time()
from sage.version import version  # noqa: E402
import sage.all  # noqa: E402,F401  (initialize lazy modules used by feature checks)

featdir = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\features"
mods = sorted(os.path.basename(p)[:-3] for p in glob.glob(os.path.join(featdir, "*.py")))
mods = [m for m in mods if m not in ("__init__", "all")]

rows = []
errors = []
for m in mods:
    try:
        module = importlib.import_module("sage.features." + m)
    except Exception as exc:
        errors.append((m, "import: %s" % type(exc).__name__))
        continue
    af = getattr(module, "all_features", None)
    if af is None:
        continue
    try:
        features = list(af())
    except Exception as exc:
        errors.append((m, "all_features: %s" % type(exc).__name__))
        continue
    for f in features:
        name = getattr(f, "name", str(f))
        try:
            present = bool(f.is_present())
        except Exception as exc:
            present = "error: %s" % (type(exc).__name__,)
        rows.append((name, present, m))

info = {
    "version": version,
    "count": len(rows),
    "present": [n for n, p, m in rows if p is True],
    "absent": [n for n, p, m in rows if p is False],
    "errors": [(n, p) for n, p, m in rows if not (p is True or p is False)],
    "module_errors": errors,
    "seconds": round(time.time() - t0, 1),
}
with open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\capability_matrix.json", "w", encoding="utf-8") as fh:
    json.dump(info, fh, indent=1)
print("features:", info["count"], "present:", len(info["present"]), "absent:", len(info["absent"]), "errors:", len(info["errors"]), "module_errors:", len(errors), "secs:", info["seconds"])
for e in errors:
    print("MODULE-ERROR", e)
