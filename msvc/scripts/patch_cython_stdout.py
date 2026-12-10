p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\misc\cython.py"
t = open(p, encoding="utf-8").read()
old = """            try:
                # Redirect stderr to errfile.  We use the file descriptor
                # number "2" instead of "sys.stderr" because we really
                # want to redirect the messages from GCC. These are sent
                # to the actual stderr, regardless of what sys.stderr is.
                sys.stderr.flush()
                with redirection(2, errfile, close=False):
                    dist.run_command("build")"""
new = """            try:
                # Redirect stderr to errfile.  We use the file descriptor
                # number "2" instead of "sys.stderr" because we really
                # want to redirect the messages from GCC. These are sent
                # to the actual stderr, regardless of what sys.stderr is.
                sys.stderr.flush()
                if sys.platform == "win32":
                    # [local native-Windows patch] MSVC cl.exe and link.exe
                    # write diagnostics to stdout as well; redirect fd 1 too.
                    sys.stdout.flush()
                    with redirection(1, errfile, close=False), \\
                         redirection(2, errfile, close=False):
                        dist.run_command("build")
                else:
                    with redirection(2, errfile, close=False):
                        dist.run_command("build")"""
if old in t:
    t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("cython.py stdout redirection patched")
else:
    print("pattern not found")
