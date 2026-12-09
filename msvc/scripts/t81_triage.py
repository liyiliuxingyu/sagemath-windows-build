import os, re
L = r"D:\sn\singular-port\doctest_baseline_logs"
files = [
 "sage/misc/edit_module.py", "sage/misc/cython.py", "sage/misc/persist.pyx",
 "sage/misc/randstate.pyx", "sage/misc/sage_ostools.pyx", "sage/misc/nested_class.pyx",
 "sage/misc/package_dir.py", "sage/misc/sageinspect.py", "sage/misc/bindable_class.py",
 "sage/structure/dynamic_class.py", "sage/structure/sage_object.pyx",
 "sage/structure/coerce_actions.pyx", "sage/rings/factorint_pari.pyx",
 "sage/structure/factorization.py", "sage/structure/parent.pyx", "sage/misc/citation.pyx",
 "sage/misc/misc_c.pyx",
]
for rel in files:
    path = os.path.join(L, rel.replace("/", "__") + ".log")
    if not os.path.exists(path):
        print("|", rel, "| NO LOG"); continue
    txt = open(path, encoding="utf-8", errors="replace").read()
    m = re.findall(r"Failed example:\n\s*(.*?)\n(?:Expected|Exception raised|Got)", txt, re.S)
    first = " ".join(m[0].split())[:110] if m else ""
    em = re.search(r"(ModuleNotFoundError|ImportError|TypeError|ValueError|AssertionError|AttributeError|NameError|OSError|FileNotFoundError|PermissionError|RuntimeError)[^\n]{0,120}", txt)
    print("|", rel, "|", first, "|", (em.group(0)[:90] if em else ""))
