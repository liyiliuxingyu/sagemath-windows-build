p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\run_doctest_baseline.py"
t = open(p, encoding="utf-8").read()
old = """        t0 = time.time()
        status, rc, tests, fails = "fail", None, None, None
        try:
            p = subprocess.run(
                [sys.executable, "-u", "-m", "sage.doctest", "--serial",
                 os.path.relpath(f, SAGE_ROOT)],
                cwd=SAGE_ROOT, capture_output=True, text=True,
                timeout=args.timeout, env=env)
            out = (p.stdout or "") + (p.stderr or "")
            rc = p.returncode
            m = re.search(r"\\[(\\d+) tests?, (\\d+) failures?", out)
            tests = int(m.group(1)) if m else None
            fails = int(m.group(2)) if m else None
            if "All tests passed" in out and rc == 0:
                status = "ok"
            with open(logpath, "w", encoding="utf-8", errors="replace") as fh:
                fh.write(out)
        except subprocess.TimeoutExpired:
            status, rc = "timeout", "timeout"
            with open(logpath, "w", encoding="utf-8") as fh:
                fh.write("TIMEOUT after " + str(args.timeout) + "s\\n")
        dt = round(time.time() - t0, 1)"""
new = """        t0 = time.time()
        status, rc, tests, fails = "fail", None, None, None
        # NOTE: do not use subprocess.PIPE here: running the doctest runner with
        # piped stdout/stderr crashes with 0xC0000409 on this native-Windows
        # build.  Redirect to a file instead (this is also what sage -t does).
        try:
            with open(logpath, "w", encoding="utf-8", errors="replace") as logf:
                p = subprocess.run(
                    [sys.executable, "-u", "-m", "sage.doctest", "--serial",
                     os.path.relpath(f, SAGE_ROOT)],
                    cwd=SAGE_ROOT, stdout=logf, stderr=subprocess.STDOUT,
                    text=True, timeout=args.timeout, env=env)
                rc = p.returncode
            with open(logpath, encoding="utf-8", errors="replace") as rh:
                out = rh.read()
            m = re.search(r"\\[(\\d+) tests?, (\\d+) failures?", out)
            tests = int(m.group(1)) if m else None
            fails = int(m.group(2)) if m else None
            if "All tests passed" in out and rc == 0:
                status = "ok"
        except subprocess.TimeoutExpired:
            status, rc = "timeout", "timeout"
            with open(logpath, "a", encoding="utf-8") as fh:
                fh.write("TIMEOUT after " + str(args.timeout) + "s\\n")
        dt = round(time.time() - t0, 1)"""
if old in t:
    t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("driver uses file redirection")
else:
    print("pattern not found")
