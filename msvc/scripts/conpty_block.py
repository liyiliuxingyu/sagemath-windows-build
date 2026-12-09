


# ---------------------------------------------------------------------------
# [local native-Windows patch] ConPTY backend (T09).
#
# Windows has no native pty. The Windows 10 1809+ pseudoconsole (ConPTY) API
# provides an equivalent; the optional pywinpty package wraps it. When it is
# installed we can offer POSIX-like interactive behaviour for child processes.
# ---------------------------------------------------------------------------
try:  # pragma: no cover - optional dependency
    from winpty import PtyProcess as _WinPtyProcess
except Exception:  # pragma: no cover
    _WinPtyProcess = None


def conpty_available():
    r"""
    Return whether the ConPTY backend (pywinpty) is available.
    """
    return _WinPtyProcess is not None


class WindowsConPTYSpawn:
    r"""
    ConPTY-backed child process with a pty-like interface.

    Mimics the small subset of the pexpect spawn API used by Sage's
    interfaces: send, sendline, read, isalive, wait and close.
    """

    def __init__(self, command, env=None, cwd=None, dimensions=(24, 80)):
        if _WinPtyProcess is None:
            raise RuntimeError("ConPTY backend needs the pywinpty package")
        self._proc = _WinPtyProcess.spawn(command, cwd=cwd, env=env,
                                          dimensions=dimensions)
        self.closed = False
        self.exitstatus = None

    def send(self, data):
        if isinstance(data, bytes):
            data = data.decode("utf-8", "replace")
        self._proc.write(data)

    def sendline(self, line=""):
        self.send(line + "\r\n")

    def read(self, size=4096):
        return self._proc.read(size)

    def isalive(self):
        return self._proc.isalive()

    def wait(self):
        import time
        while self._proc.isalive():
            time.sleep(0.05)
        try:
            self.exitstatus = self._proc.exitstatus
        except Exception:
            self.exitstatus = None
        return self.exitstatus

    def close(self, force=True):
        if not self.closed:
            self.closed = True
            try:
                self._proc.close(force=force)
            except Exception:
                pass
