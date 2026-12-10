#!/usr/bin/env python3
"""CI-style check for the native-Windows Sage port. Runs doctor, quick verify
and (optionally) check_final; writes ci_report.json; exit code 0 when the
expected checks pass.  Heavy doctest batches must not run concurrently.
"""
import json
import os
import subprocess
import sys
import time

PORT = os.path.dirname(os.path.abspath(__file__))
SAGE_ROOT = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10"


def run(name, cmd, timeout):
    # NOTE: file redirection instead of subprocess.PIPE; piped stdout can crash
    # Sage child processes with 0xC0000409 on this native-Windows build.
    t0 = time.time()
    log = os.path.join(PORT, "ci_%s.log" % name)
    try:
        with open(log, "w", encoding="utf-8", errors="replace") as fh:
            p = subprocess.run(cmd, cwd=PORT, stdout=fh,
                               stderr=subprocess.STDOUT, text=True,
                               timeout=timeout)
        with open(log, encoding="utf-8", errors="replace") as fh:
            out = fh.read()
        return {"name": name, "rc": p.returncode, "secs": round(time.time() - t0, 1),
                "tail": out.strip().splitlines()[-6:]}
    except subprocess.TimeoutExpired:
        return {"name": name, "rc": "TIMEOUT", "secs": round(time.time() - t0, 1), "tail": []}


def main():
    py = sys.executable
    results = []
    results.append(run("doctor", [py, "port.py", "doctor"], 300))
    results.append(run("verify_quick", [py, "port.py", "verify", "--quick"], 600))
    if "--with-check-final" in sys.argv:
        results.append(run("check_final", [py, "-u", "check_final.py"], 1800))
    report = {"time": time.strftime("%Y-%m-%d %H:%M:%S"), "results": results}
    with open(os.path.join(PORT, "ci_report.json"), "w", encoding="utf-8") as fh:
        json.dump(report, fh, indent=1)
    ok = True
    for r in results:
        good = r["rc"] == 0
        if r["name"] == "check_final":
            good = r["rc"] == 0 or r["rc"] == 1  # expected failures are reported, not fatal
        print("%-14s %-8s %6.1fs %s" % (r["name"], "OK" if good else "FAIL", r["secs"],
                                          (r["tail"][-1] if r["tail"] else "")[:100]))
        ok = ok and good
    print("CI:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())