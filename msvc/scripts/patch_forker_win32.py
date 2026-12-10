p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\doctest\forker.py"
t = open(p, encoding="utf-8").read()

# 1) __init__: Windows branch (no os.dup of console streams; StringIO capture)
old = """        self.spoofing = False
        self.real_stdin = os.fdopen(os.dup(sys.stdin.fileno()), "r")
        self.real_stdout = os.fdopen(os.dup(sys.stdout.fileno()), "w")
        self.real_stderr = os.fdopen(os.dup(sys.stderr.fileno()), "w")
        self.position = 0
"""
new = """        self.spoofing = False
        # [local native-Windows patch] os.dup() on the console streams is
        # unreliable on Windows and a doctest exception can leave the duped
        # stream closed (ValueError: I/O operation on closed file).  Capture
        # with an in-memory StringIO instead; this only loses the output of
        # C-level writes, not Python-level doctest output.
        self._win32 = (sys.platform == "win32")
        if self._win32:
            import io
            self._capture = io.StringIO()
            self.real_stdin = sys.stdin
            self.real_stdout = sys.stdout
            self.real_stderr = sys.stderr
            self._saved_stdout = sys.stdout
            self._saved_stderr = sys.stderr
        else:
            self.real_stdin = os.fdopen(os.dup(sys.stdin.fileno()), "r")
            self.real_stdout = os.fdopen(os.dup(sys.stdout.fileno()), "w")
            self.real_stderr = os.fdopen(os.dup(sys.stderr.fileno()), "w")
        self.position = 0
"""
assert old in t
t = t.replace(old, new, 1)

# 2) start_spoofing
old = """        if not self.spoofing:
            sys.stdout.flush()
            sys.stderr.flush()
            self.outfile.flush()
            os.dup2(self.infile.fileno(), sys.stdin.fileno())
            os.dup2(self.outfile.fileno(), sys.stdout.fileno())
            os.dup2(self.outfile.fileno(), sys.stderr.fileno())
            self.spoofing = True
"""
new = """        if not self.spoofing:
            if self._win32:
                self._saved_stdout = sys.stdout
                self._saved_stderr = sys.stderr
                sys.stdout = self._capture
                sys.stderr = self._capture
                self.spoofing = True
                return
            sys.stdout.flush()
            sys.stderr.flush()
            self.outfile.flush()
            os.dup2(self.infile.fileno(), sys.stdin.fileno())
            os.dup2(self.outfile.fileno(), sys.stdout.fileno())
            os.dup2(self.outfile.fileno(), sys.stderr.fileno())
            self.spoofing = True
"""
assert old in t
t = t.replace(old, new, 1)

# 3) stop_spoofing
old = """        if self.spoofing:
            sys.stdout.flush()
            sys.stderr.flush()
            self.real_stdout.flush()
            self.real_stderr.flush()
            os.dup2(self.real_stdin.fileno(), sys.stdin.fileno())
            os.dup2(self.real_stdout.fileno(), sys.stdout.fileno())
            os.dup2(self.real_stderr.fileno(), sys.stderr.fileno())
            self.spoofing = False
"""
new = """        if self.spoofing:
            if self._win32:
                # Discard a stdout that was closed by a failing doctest
                # instead of crashing in flush().
                for stream in (sys.stdout, sys.stderr):
                    try:
                        stream.flush()
                    except (ValueError, OSError):
                        pass
                sys.stdout = self._saved_stdout
                sys.stderr = self._saved_stderr
                self.spoofing = False
                return
            sys.stdout.flush()
            sys.stderr.flush()
            self.real_stdout.flush()
            self.real_stderr.flush()
            os.dup2(self.real_stdin.fileno(), sys.stdin.fileno())
            os.dup2(self.real_stdout.fileno(), sys.stdout.fileno())
            os.dup2(self.real_stderr.fileno(), sys.stderr.fileno())
            self.spoofing = False
"""
assert old in t
t = t.replace(old, new, 1)

# 4) getvalue
old = """        sys.stdout.flush()
        self.outfile.seek(self.position)
        result = self.outfile.read()
        self.position = self.outfile.tell()
"""
new = """        if self._win32:
            result = self._capture.getvalue()[self.position:]
            self.position = len(self._capture.getvalue())
        else:
            sys.stdout.flush()
            self.outfile.seek(self.position)
            result = self.outfile.read()
            self.position = self.outfile.tell()
"""
assert old in t
t = t.replace(old, new, 1)

# 5) __del__: do not close the console streams on Windows
old = """        for stream in ('stdin', 'stdout', 'stderr'):
            getattr(self, 'real_' + stream).close()
"""
new = """        if not self._win32:
            for stream in ('stdin', 'stdout', 'stderr'):
                getattr(self, 'real_' + stream).close()
"""
assert old in t
t = t.replace(old, new, 1)

open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("forker.py Windows StringIO spoofing patched")
