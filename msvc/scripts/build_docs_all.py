
"""Build all documented Meson doc targets sequentially (-j1), resumably."""
import json
import os
import subprocess
import sys
import time

ROOT = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10"
BUILD = os.path.join(ROOT, "build", "cp312")
TARGETS = os.path.join(BUILD, "meson-info", "intro-targets.json")
LOGDIR = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\docs_build"
MESON = [sys.executable, "-m", "mesonbuild.mesonmain", "compile",
         "-C", BUILD, "-j1"]

os.makedirs(LOGDIR, exist_ok=True)

def target_names():
    with open(TARGETS, encoding="utf-8") as f:
        data = json.load(f)
    return [t["name"] for t in data if isinstance(t.get("name"), str)]

def run_target(name, logpath):
    t0 = time.time()
    with open(logpath, "a", encoding="utf-8", errors="replace") as log:
        log.write("\n===== %s (%s) =====\n" % (name, time.strftime("%Y-%m-%d %H:%M:%S")))
        log.flush()
        p = subprocess.run(MESON + [name], cwd=ROOT, stdout=log,
                           stderr=subprocess.STDOUT)
    dt = time.time() - t0
    return p.returncode, dt

def stage(prefix, logname):
    names = [n for n in target_names() if n.startswith(prefix)]
    names.sort()
    logpath = os.path.join(LOGDIR, logname)
    print("stage %s: %d targets" % (prefix, len(names)), flush=True)
    failures = []
    for i, name in enumerate(names, 1):
        rc, dt = run_target(name, logpath)
        status = "ok" if rc == 0 else "FAIL rc=%d" % rc
        print("[%d/%d] %-60s %-10s %.1fs" % (i, len(names), name, status, dt),
              flush=True)
        if rc != 0:
            failures.append(name)
    print("stage %s done, failures: %d" % (prefix, len(failures)), flush=True)
    if failures:
        with open(os.path.join(LOGDIR, "failures_" + logname), "w",
                  encoding="utf-8") as f:
            f.write("\n".join(failures) + "\n")
    return failures

def main():
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    failures = []
    if which in ("all", "inventory"):
        failures += stage("doc-inventory-", "inventory.log")
    if which in ("all", "html"):
        failures += stage("doc-html-", "html.log")
    print("FAILURES:", failures, flush=True)
    return 1 if failures else 0

if __name__ == "__main__":
    sys.exit(main())
