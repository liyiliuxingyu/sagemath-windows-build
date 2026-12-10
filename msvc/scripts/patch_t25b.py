p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\cli\__init__.py"
lines = open(p, encoding="utf-8").read().split(chr(10))
out = []
replaced = False
i = 0
while i < len(lines):
    line = lines[i]
    if not replaced and 'if cmd in ("-i", "--install")' in line:
        # skip old block until the "return 1" line
        j = i
        while j < len(lines) and lines[j].strip() != "return 1":
            j += 1
        out.append('    if cmd in ("-i", "--install"):')
        out.append("        return _run_install(rest)")
        i = j + 1
        replaced = True
        continue
    out.append(line)
    i += 1
text = chr(10).join(out)
text = text.replace("  -i, --install PKG       not supported on native Windows (see HANDOFF notes)",
                    "  -i, --install PKG       install/register pure-data packages (see port notes)", 1)
func = '''

# ---------------------------------------------------------------------------
# sage -i / --install (native-Windows port)
# ---------------------------------------------------------------------------
#: Pure-data packages that can be installed/registered on this port with pip
#: (they contain no compiled extension modules).
_PURE_DATA_PACKAGES = {
    "database_knotinfo",
    "database_matroids",
}

#: Where the port keeps track of the packages that sage -i registered.
_PORT_REGISTRY = r"D:\\Users\\liyi\\Documents\\deepseek-harness\\sagemath\\sn\\winports\\installed_spkgs.json"


def _load_registry():
    import json
    try:
        with open(_PORT_REGISTRY, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def _save_registry(registry):
    import json
    import os
    os.makedirs(os.path.dirname(_PORT_REGISTRY), exist_ok=True)
    with open(_PORT_REGISTRY, "w", encoding="utf-8") as f:
        json.dump(registry, f, indent=2, sort_keys=True)
        f.write(chr(10))


def _run_install(rest):
    """[local native-Windows patch] Minimal sage -i implementation.

    Only pure-data packages can be installed automatically (with pip, which is
    allowed by the port policy); compiled spkg packages are not supported and
    produce a friendly message pointing at the conda_fetch.py workflow.
    """
    import datetime
    import importlib.util
    import subprocess
    import sys

    names = [a for a in rest if not a.startswith("-")]
    if not names:
        print("usage: sage -i PACKAGE [PACKAGE ...]")
        print("On this native-Windows port only pure-data packages (for example")
        print("database_knotinfo) can be installed automatically; compiled")
        print("packages must be built with MSVC (see HANDOFF.md).")
        return 1

    registry = _load_registry()
    failed = 0
    for pkg in names:
        if pkg not in _PURE_DATA_PACKAGES:
            print("sage -i %s: not supported by the native-Windows port." % pkg)
            print("  This is a compiled package (or unknown): build it with MSVC")
            print("  or fetch a prebuilt conda package with conda_fetch.py;")
            print("  see HANDOFF.md / STATUS.md for the supported packages.")
            failed += 1
            continue
        if importlib.util.find_spec(pkg) is None:
            print("sage -i %s: installing with pip ..." % pkg)
            rc = subprocess.call([sys.executable, "-m", "pip", "install", pkg])
            if rc != 0:
                print("sage -i %s: pip install failed (exit code %s)" % (pkg, rc))
                failed += 1
                continue
        registry[pkg] = {
            "installed_at": datetime.datetime.now().isoformat(timespec="seconds"),
            "method": "pip",
        }
        _save_registry(registry)
        print("sage -i %s: installed/registered (see %s)" % (pkg, _PORT_REGISTRY))
    return 0 if failed == 0 else 1
'''
if "def _run_install(" not in text:
    marker = "def _dispatch_compat_command(args):"
    idx = text.find(marker)
    assert idx > 0
    text = text[:idx] + func + chr(10) + text[idx:]
    print("install function inserted")
else:
    print("already present")
open(p, "w", encoding="utf-8", newline=chr(10)).write(text)
print("dispatch replaced:", replaced)
