import os

# 1) add run_isolated() to sage/doctest/control.py
ctrl = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\doctest\control.py"
t = open(ctrl, encoding="utf-8").read()
if "def run_isolated(" not in t:
    func = '''

def run_isolated(paths, timeout=300.0, jobs=1):
    """[local native-Windows patch] Run doctests file by file in subprocesses.

    Each file is doctested in its own child process (the ordinary serial
    runner), which provides isolation and a hard per-file timeout on Windows.
    jobs > 1 runs that many child processes concurrently.
    """
    import subprocess
    import sys
    import time
    from concurrent.futures import ThreadPoolExecutor

    paths = list(paths)
    if not paths:
        print("no files to doctest")
        return 2

    def run_one(path):
        t0 = time.time()
        cmd = [sys.executable, "-m", "sage.doctest", "--serial", path]
        try:
            proc = subprocess.run(cmd, timeout=timeout,
                                  stdout=subprocess.PIPE,
                                  stderr=subprocess.STDOUT,
                                  text=True, errors="replace")
        except subprocess.TimeoutExpired:
            return path, "TIMEOUT", time.time() - t0, ""
        if proc.returncode == 0:
            return path, "PASS", time.time() - t0, ""
        return path, "FAIL", time.time() - t0, proc.stdout[-2000:]

    if jobs is None or jobs < 1:
        jobs = 1
    jobs = min(jobs, len(paths))
    results = []
    if jobs == 1:
        for path in paths:
            results.append(run_one(path))
    else:
        with ThreadPoolExecutor(max_workers=jobs) as pool:
            results = list(pool.map(run_one, paths))

    passed = failed = timedout = 0
    for i, (path, status, dt, output) in enumerate(results, 1):
        print("[%d/%d] %-8s %s (%.1fs)" % (i, len(results), status, path, dt),
              flush=True)
        if status == "PASS":
            passed += 1
        elif status == "TIMEOUT":
            timedout += 1
        else:
            failed += 1
            if output:
                print(output)
    print("summary: %d passed, %d failed, %d timeout(s)"
          % (passed, failed, timedout))
    return 0 if failed == 0 and timedout == 0 else 1
'''
    open(ctrl, "a", encoding="utf-8").write(func)
    print("control.py: run_isolated added")
else:
    print("control.py: already present")

# 2) add options to sage/doctest/__main__.py parser and dispatch in main()
mainp = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\doctest\__main__.py"
t = open(mainp, encoding="utf-8").read()
old_parser = "    parser.add_argument(\"filenames\", help=\"file names\", nargs='*')"
if "--windows-isolated" not in t:
    assert old_parser in t, "filenames parser line not found"
    new_parser = ("    parser.add_argument(\"--windows-isolated\", action=\"store_true\","
                  + chr(10) + "                        help=\"[local Windows patch] run each file in its own subprocess with a timeout\")"
                  + chr(10) + "    parser.add_argument(\"--isolated-timeout\", type=float, default=300.0,"
                  + chr(10) + "                        help=\"per-file timeout in seconds for --windows-isolated\")"
                  + chr(10) + "    parser.add_argument(\"--isolated-jobs\", type=int, default=1,"
                  + chr(10) + "                        help=\"number of concurrent child processes for --windows-isolated\")"
                  + chr(10) + old_parser)
    t = t.replace(old_parser, new_parser, 1)
    old_parse = "    args = parser.parse_args(new_arguments)"
    add_dispatch = (old_parse + chr(10) + chr(10)
                    + "    if args.windows_isolated:" + chr(10)
                    + "        from sage.doctest.control import run_isolated" + chr(10)
                    + "        return run_isolated(args.filenames," + chr(10)
                    + "                            timeout=args.isolated_timeout," + chr(10)
                    + "                            jobs=args.isolated_jobs)")
    assert old_parse in t
    t = t.replace(old_parse, add_dispatch, 1)
    open(mainp, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("__main__.py: options + dispatch added")
else:
    print("__main__.py: already present")

# 3) cli: do not prepend --serial when --windows-isolated is used
cli = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\cli\__init__.py"
t = open(cli, encoding="utf-8").read()
old = 'if not any(a in ("-p", "--parallel") for a in rest):'
new = 'if not any(a in ("-p", "--parallel", "--windows-isolated") for a in rest):'
if old in t:
    t = t.replace(old, new, 1)
    open(cli, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("cli.py: isolated flag respected")
else:
    print("cli.py: pattern not found")
