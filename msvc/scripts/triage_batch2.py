import glob, os, re
LOGDIR = r"D:\sn\singular-port\doctest_baseline_logs"
fails = ["coerce_actions.pyx","dynamic_class.py","factorization.py","parent.pyx","sage_object.pyx"]
for f in fails:
    p = os.path.join(LOGDIR, "sage__structure__" + f + ".log")
    if not os.path.exists(p):
        print("==", f, "NO LOG"); continue
    txt = open(p, encoding="utf-8", errors="replace").read()
    m = re.search(r"(\d+) doctests? failed", txt)
    fes = re.findall(r"Failed example:\n(.*?)\n(?:Expected|Exception raised|Got)", txt, re.S)
    first = " ".join(fes[0].split())[:170] if fes else ""
    print("==", f, "| fails:", m.group(1) if m else "?", "|", first)
