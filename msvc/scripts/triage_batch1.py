import glob, os, re
LOGDIR = r"D:\sn\singular-port\doctest_baseline_logs"
fails = ["bindable_class.py","citation.pyx","cython.py","edit_module.py","gperftools.py","inline_fortran.py","latex_standalone.py","lazy_import_cache.py","misc_c.pyx","nested_class.pyx","package_dir.py","persist.pyx","randstate.pyx","sage_ostools.pyx","sagedoc.py","sageinspect.py","temporary_file.py"]
for f in fails:
    p = os.path.join(LOGDIR, "sage__misc__" + f.replace(".", ".") + ".log")
    if not os.path.exists(p):
        p = os.path.join(LOGDIR, "sage__misc__" + f + ".log")
    if not os.path.exists(p):
        print("==", f, "NO LOG"); continue
    txt = open(p, encoding="utf-8", errors="replace").read()
    m = re.search(r"(\d+) doctests? failed", txt)
    items = re.findall(r"File \"([^\"]+)\", line \d+, in [^\n]+", txt)
    fes = re.findall(r"Failed example:\n(.*?)\n(?:Expected|Exception raised|Got)", txt, re.S)
    first = ""
    if fes:
        first = " ".join(fes[0].split())[:150]
    print("==", f, "| fails:", m.group(1) if m else "?", "|", first)
