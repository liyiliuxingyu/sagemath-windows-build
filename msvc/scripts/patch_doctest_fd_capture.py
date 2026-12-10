p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\doctest\forker.py"
t = open(p, encoding="utf-8").read()

old1 = """        self._win32 = (sys.platform == "win32")
        if self._win32:
            import io
            self._capture = io.StringIO()
            self.real_stdin = sys.stdin
            self.real_stdout = sys.stdout
            self.real_stderr = sys.stderr
            self._saved_stdout = sys.stdout
            self._saved_stderr = sys.stderr"""
new1 = """        self._win32 = (sys.platform == "win32")
        if self._win32:
            import io
            self._capture = io.StringIO()
            # [local native-Windows port] additionally capture OS-level output
            # (child processes, C-level writes) via a temporary file, so that
            # doctests like GAP's Exec() and os.system() see it.
            self._fd_capture = tempfile.TemporaryFile()
            self._fd_position = 0
            self._saved_fd1 = None
            self._saved_fd2 = None
            self.real_stdin = sys.stdin
            self.real_stdout = sys.stdout
            self.real_stderr = sys.stderr
            self._saved_stdout = sys.stdout
            self._saved_stderr = sys.stderr"""
if old1 in t:
    t = t.replace(old1, new1, 1)
    print("init patched")
else:
    print("init pattern not found")

old2 = """            if self._win32:
                self._saved_stdout = sys.stdout
                self._saved_stderr = sys.stderr
                sys.stdout = self._capture
                sys.stderr = self._capture
                self.spoofing = True
                return"""
new2 = """            if self._win32:
                self._saved_stdout = sys.stdout
                self._saved_stderr = sys.stderr
                sys.stdout = self._capture
                sys.stderr = self._capture
                # capture OS-level output into a temporary file as well
                try:
                    sys.stdout.flush()
                    sys.stderr.flush()
                    self._saved_fd1 = os.dup(1)
                    self._saved_fd2 = os.dup(2)
                    fd = self._fd_capture.fileno()
                    os.dup2(fd, 1)
                    os.dup2(fd, 2)
                except OSError:
                    for name in ("_saved_fd1", "_saved_fd2"):
                        sfd = getattr(self, name, None)
                        if sfd is not None:
                            try:
                                os.close(sfd)
                            except OSError:
                                pass
                            setattr(self, name, None)
                self.spoofing = True
                return"""
if old2 in t:
    t = t.replace(old2, new2, 1)
    print("start patched")
else:
    print("start pattern not found")

old3 = """                for stream in (sys.stdout, sys.stderr):
                    try:
                        stream.flush()
                    except (ValueError, OSError):
                        pass
                sys.stdout = self._saved_stdout
                sys.stderr = self._saved_stderr
                self.spoofing = False
                return"""
new3 = """                for stream in (sys.stdout, sys.stderr):
                    try:
                        stream.flush()
                    except (ValueError, OSError):
                        pass
                if self._saved_fd1 is not None:
                    try:
                        os.dup2(self._saved_fd1, 1)
                        os.dup2(self._saved_fd2, 2)
                    finally:
                        for name in ("_saved_fd1", "_saved_fd2"):
                            sfd = getattr(self, name, None)
                            if sfd is not None:
                                try:
                                    os.close(sfd)
                                except OSError:
                                    pass
                                setattr(self, name, None)
                sys.stdout = self._saved_stdout
                sys.stderr = self._saved_stderr
                self.spoofing = False
                return"""
if old3 in t:
    t = t.replace(old3, new3, 1)
    print("stop patched")
else:
    print("stop pattern not found")

old4 = """        if self._win32:
            result = self._capture.getvalue()[self.position:]
            self.position = len(self._capture.getvalue())
        else:"""
new4 = """        if self._win32:
            result = self._capture.getvalue()[self.position:]
            self.position = len(self._capture.getvalue())
            fd_text = ""
            cap = getattr(self, "_fd_capture", None)
            if cap is not None:
                try:
                    cap.flush()
                    cap.seek(self._fd_position)
                    data = cap.read()
                    self._fd_position = cap.tell()
                    if isinstance(data, bytes):
                        data = data.decode("utf-8", "replace")
                    fd_text = data
                except (OSError, ValueError):
                    pass
            result = fd_text + result
        else:"""
if old4 in t:
    t = t.replace(old4, new4, 1)
    print("getvalue patched")
else:
    print("getvalue pattern not found")

open(p, "w", encoding="utf-8", newline="\n").write(t)
print("forker.py saved")
