#!/usr/bin/env python3
"""Resumable doctest baseline runner for the native-Windows Sage port.

Usage (inside the sage-dev environment):
    python -u run_doctest_baseline.py --include src/sage/misc --timeout 900
    python -u run_doctest_baseline.py --include src/sage/rings src/sage/structure --tag batch2
Results are stored in doctest_baseline_state.json (resumable); per-file logs in
doctest_baseline_logs/; a markdown summary is written to T18_REGRESSION_auto.md.
"""
import argparse
import glob
import json
import os
import re
import subprocess
import sys
import time

PORT = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port"
SAGE_ROOT = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10"
SRC = os.path.join(SAGE_ROOT, "src")
STATE = os.path.join(PORT, "doctest_baseline_state.json")
LOCK = os.path.join(PORT, "doctest_baseline.lock")
LOGDIR = os.path.join(PORT, "doctest_baseline_logs")
REPORT = os.path.join(PORT, "T18_REGRESSION_auto.md")


def _resolve(pat):
    candidates = [pat, os.path.join(SAGE_ROOT, pat), os.path.join(SRC, pat)]
    for c in candidates:
        if os.path.isdir(c) or glob.glob(c):
            return c
    return None


def discover(patterns):
    files = set()
    for pat in patterns:
        path = _resolve(pat)
        if path is None:
            print("WARNING: pattern not found:", pat, flush=True)
            continue
        if os.path.isdir(path):
            for root, dirs, fs in os.walk(path):
                dirs[:] = [d for d in dirs if d != "__pycache__"]
                for f in fs:
                    if f.endswith((".py", ".pyx")) and not f.endswith(".pxd"):
                        files.add(os.path.join(root, f))
        else:
            for f in glob.glob(path, recursive=True):
                if f.endswith((".py", ".pyx")) and not f.endswith(".pxd"):
                    files.add(f)
    return sorted({os.path.normpath(f) for f in files})


def _acquire_lock():
    """Prevent two baseline drivers from running at the same time.

    Concurrent Sage processes race on the shared ~/.sage cache; the second
    driver instead fails fast with a clear message.
    """
    try:
        import msvcrt
        fh = open(LOCK, "w")
        msvcrt.locking(fh.fileno(), msvcrt.LK_NBLCK, 1)
        return fh
    except Exception:
        return None


def main():
    lock = _acquire_lock()
    if lock is None:
        print("another doctest baseline driver is already running "
              "(see doctest_baseline.lock); refusing to start a second one")
        return 2
    ap = argparse.ArgumentParser()
    ap.add_argument("--include", nargs="+", required=True)
    ap.add_argument("--timeout", type=int, default=900, help="per-file timeout (s)")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--tag", default="baseline")
    ap.add_argument("--rerun-failed", action="store_true")
    args = ap.parse_args()

    os.makedirs(LOGDIR, exist_ok=True)
    state = {"runs": {}}
    if os.path.exists(STATE):
        with open(STATE, encoding="utf-8") as fh:
            state = json.load(fh)
        # normalise keys and merge duplicates (earlier runs used mixed path separators)
        merged = {}
        for k, v in state.get("runs", {}).items():
            key = os.path.normpath(k)
            if key not in merged or (v.get("time") or "") > (merged[key].get("time") or ""):
                merged[key] = v
        state["runs"] = merged
    expected = {}
    expected_path = os.path.join(PORT, "doctest_baseline_expected.json")
    if os.path.exists(expected_path):
        with open(expected_path, encoding="utf-8") as fh:
            expected = json.load(fh)

    files = discover(args.include)
    print("discovered:", len(files), "files", flush=True)
    todo = [
        f for f in files
        if f not in state["runs"] or (args.rerun_failed and state["runs"][f].get("status") != "ok")
    ]
    if args.limit:
        todo = todo[: args.limit]
    print("todo:", len(todo), flush=True)

    env = dict(os.environ)
    for i, f in enumerate(todo, 1):
        f = os.path.normpath(f)
        rel = os.path.relpath(f, SRC).replace("\\", "/")
        logpath = os.path.join(LOGDIR, rel.replace("/", "__") + ".log")
        t0 = time.time()
        status, rc, tests, fails = "fail", None, None, None
        # NOTE: do not use subprocess.PIPE here: running the doctest runner with
        # piped stdout/stderr crashes with 0xC0000409 on this native-Windows
        # build.  Redirect to a file instead (this is also what sage -t does).
        # Use Popen + taskkill /T for the timeout: subprocess.run(timeout=...)
        # does not reliably terminate the whole doctest process tree here.
        try:
            with open(logpath, "w", encoding="utf-8", errors="replace") as logf:
                p = subprocess.Popen(
                    [sys.executable, "-u", "-m", "sage.doctest", "--serial",
                     os.path.relpath(f, SAGE_ROOT)],
                    cwd=SAGE_ROOT, stdout=logf, stderr=subprocess.STDOUT,
                    text=True, env=env)
                try:
                    rc = p.wait(timeout=args.timeout)
                except subprocess.TimeoutExpired:
                    subprocess.call(['taskkill', '/F', '/T', '/PID', str(p.pid)],
                                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    try:
                        p.wait(timeout=30)
                    except Exception:
                        pass
                    rc = 'TIMEOUT'
                    status = 'timeout'
            with open(logpath, encoding="utf-8", errors="replace") as rh:
                out = rh.read()
            if rc != 'TIMEOUT':
                m = re.search(r"\[(\d+) tests?", out)
                tests = int(m.group(1)) if m else None
                mf = re.search(r"(\d+) failures?", out)
                fails = int(mf.group(1)) if mf else (0 if status == "ok" else None)
                if "All tests passed" in out and rc == 0:
                    status = "ok"
            else:
                with open(logpath, "a", encoding="utf-8") as fh:
                    fh.write("TIMEOUT after " + str(args.timeout) + "s (process tree killed)\n")
        except Exception as exc:
            status, rc = "fail", "EXC"
            with open(logpath, "a", encoding="utf-8") as fh:
                fh.write("DRIVER EXCEPTION: " + str(exc)[:300] + "\n")
        dt = round(time.time() - t0, 1)
        if status != "ok" and rel in expected:
            status = "expected"
        state["runs"][f] = {
            "rel": rel, "status": status, "rc": rc, "tests": tests,
            "failures": fails, "secs": dt, "tag": args.tag, "log": logpath,
            "time": time.strftime("%Y-%m-%d %H:%M:%S"),
        }
        with open(STATE, "w", encoding="utf-8") as fh:
            json.dump(state, fh, indent=1)
        print("[%d/%d] %-60s %-7s %7.1fs tests=%s fails=%s"
              % (i, len(todo), rel, status, dt, tests, fails), flush=True)

    runs = list(state["runs"].values())
    ok = sum(1 for r in runs if r["status"] == "ok")
    exp = [r for r in runs if r["status"] == "expected"]
    bad = [r for r in runs if r["status"] not in ("ok", "expected")]
    print("SUMMARY ok=%d expected=%d fail/timeout=%d total=%d"
          % (ok, len(exp), len(bad), len(runs)), flush=True)
    for r in exp:
        print("  EXPECTED %-55s (%s)" % (r["rel"], expected.get(r["rel"], "")), flush=True)
    for r in bad[:80]:
        print("  FAIL %-60s %s rc=%s" % (r["rel"], r["status"], r["rc"]), flush=True)

    with open(REPORT, "w", encoding="utf-8") as fh:
        fh.write("# Automated doctest baseline (resumable)\n\n")
        fh.write("Generated: " + time.strftime("%Y-%m-%d %H:%M:%S") + "\n\n")
        fh.write("State file: doctest_baseline_state.json\n\n")
        fh.write("| file | status | tests | failures | secs |\n")
        fh.write("|---|---|---|---|---|\n")
        for r in sorted(runs, key=lambda r: r["rel"]):
            fh.write("| %s | %s | %s | %s | %s |\n"
                     % (r["rel"], r["status"], r["tests"], r["failures"], r["secs"]))
    print("report:", REPORT, flush=True)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
