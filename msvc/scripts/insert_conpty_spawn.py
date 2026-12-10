import re

p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\interfaces\sagespawn.py"
t = open(p, encoding="utf-8").read()

header_old = '''import shlex

from pexpect.popen_spawn import PopenSpawn

from sage.interfaces.process import ContainChildren'''
header_new = '''import os
import re
import shlex
import threading
import time

import pexpect
from pexpect.popen_spawn import PopenSpawn

from sage.interfaces.process import ContainChildren'''
if header_old in t:
    t = t.replace(header_old, header_new)
    print("imports added")
else:
    print("header pattern not found")

marker = "class SageSpawn(PopenSpawn):"
conpty_code = '''
# ---------------------------------------------------------------------------
# [local native-Windows port] pexpect-compatible ConPTY spawn.
# ---------------------------------------------------------------------------

_ANSI_RE = re.compile(
    rb"\\x1b\\[[0-9;?]*[ -/]*[@-~]"      # CSI sequences
    rb"|\\x1b\\][^\\x07]*(?:\\x07|$)"     # OSC sequences
    rb"|\\x1b[@-_]"                     # other two-byte escapes
)


class ConPTYSpawn:
    r"""
    pexpect-spawn compatible child process backed by a ConPTY (pywinpty).

    Sage's pexpect interfaces need a pty to get interactive prompts.  On
    native Windows WindowsSpawn uses plain pipes, which makes most programs
    run in non-interactive mode and hide their prompts (for example PARI/GP
    only prints "? " when it thinks it is on a terminal).  This class runs
    the child on a Windows pseudoconsole and implements the small subset of
    the pexpect API used by Expect.
    """

    def __init__(self, command, logfile=None, timeout=None, env=None,
                 name=None, echo=False, preexec_fn=None, quit_string=None,
                 maxread=4194304, cwd=None, **kwds):
        from sage.interfaces.sagespawn import _WinPtyProcess
        if _WinPtyProcess is None:
            raise RuntimeError("ConPTY backend needs the pywinpty package")
        self.quit_string = quit_string
        self.name = name or "ConPTYSpawn"
        self.logfile = logfile
        self.timeout = timeout
        self.closed = False
        self.flag_eof = False
        self.before = b""
        self.after = b""
        self.match = None
        self._buf = b""
        self._pending = b""
        self._lock = threading.Lock()
        self._stop = False
        if isinstance(command, str):
            args = shlex.split(command, posix=False)
            args = [a[1:-1] if (len(a) > 2 and a[0] == a[-1]
                                and a[0] in ("'", '"')) else a
                    for a in args]
        else:
            args = list(command)
        if not args:
            raise ValueError("empty command")
        self._proc = _WinPtyProcess.spawn(args, cwd=cwd, env=env,
                                          dimensions=(24, 500))
        self.pid = self._proc.pid
        # os.write(child_fd, ...) compatibility: a pipe pumped into the pty.
        self._send_r, self._send_w = os.pipe()
        self.child_fd = self._send_w
        self.ptyproc = SagePtyProcStub()
        self._reader = threading.Thread(target=self._reader_loop, daemon=True)
        self._reader.start()
        self._pump = threading.Thread(target=self._pump_loop, daemon=True)
        self._pump.start()
        self.delaybeforesend = None
        self.delayafterread = None

    # -- background threads -------------------------------------------------
    def _reader_loop(self):
        while not self._stop:
            try:
                data = self._proc.read(4096)
            except EOFError:
                with self._lock:
                    self._pending += b"\\x00EOF\\x00"
                return
            except Exception:
                with self._lock:
                    self._pending += b"\\x00EOF\\x00"
                return
            if data:
                try:
                    raw = data.encode("utf-8", "replace") if isinstance(data, str) else data
                except Exception:
                    raw = b""
                if raw:
                    with self._lock:
                        self._pending += raw

    def _pump_loop(self):
        while not self._stop:
            try:
                data = os.read(self._send_r, 4096)
            except OSError:
                return
            if not data:
                return
            try:
                self._proc.write(data.decode("utf-8", "replace"))
            except Exception:
                return

    # -- helpers ------------------------------------------------------------
    def _take(self):
        with self._lock:
            chunk, self._pending = self._pending, b""
        return chunk

    def _log(self, data):
        if self.logfile is not None:
            try:
                self.logfile.write(data)
            except TypeError:
                self.logfile.write(data.decode("utf-8", "replace"))

    def _compile(self, pattern):
        if isinstance(pattern, (list, tuple)):
            return [self._compile(p) for p in pattern]
        if hasattr(pattern, "search"):
            return pattern
        if isinstance(pattern, bytes):
            return re.compile(pattern)
        return re.compile(pattern.encode("utf-8"))

    def _read_available(self, timeout):
        deadline = None
        if timeout not in (None, -1) and timeout is not False:
            deadline = time.time() + float(timeout)
        elif self.timeout not in (None, -1):
            deadline = time.time() + float(self.timeout)
        while True:
            chunk = self._take()
            if chunk:
                eof = b"\\x00EOF\\x00" in chunk
                chunk = chunk.replace(b"\\x00EOF\\x00", b"")
                with self._lock:
                    self._buf += chunk
                    self._buf = _ANSI_RE.sub(b"", self._buf)
                if eof:
                    self.flag_eof = True
                return True
            if self.flag_eof:
                return True
            if deadline is not None and time.time() > deadline:
                return False
            time.sleep(0.02)

    def expect(self, pattern, timeout=-1):
        compiled = self._compile(pattern)
        if not isinstance(compiled, list):
            compiled = [compiled]
        while True:
            for i, rx in enumerate(compiled):
                m = rx.search(self._buf)
                if m:
                    self.before = self._buf[:m.start()]
                    self.after = m.group(0)
                    self.match = m
                    self._buf = self._buf[m.end():]
                    self._log(self.before)
                    return i
            if self.flag_eof and not self._buf:
                raise pexpect.EOF("End Of File (EOF).\\n" + repr(self))
            if not self._read_available(timeout):
                raise pexpect.TIMEOUT("Timeout exceeded.")

    def read_nonblocking(self, size=1, timeout=None):
        deadline = None
        if timeout not in (None, -1):
            deadline = time.time() + float(timeout)
        while len(self._buf) < size:
            if not self._read_available(timeout):
                break
            if self.flag_eof:
                break
            if deadline is not None and time.time() > deadline:
                break
        out, self._buf = self._buf[:size], self._buf[size:]
        if not out and self.flag_eof:
            raise pexpect.EOF("End Of File (EOF).")
        self._log(out)
        return out

    def readline(self, size=-1):
        while b"\\n" not in self._buf:
            if not self._read_available(None):
                break
            if self.flag_eof:
                break
        try:
            idx = self._buf.index(b"\\n") + 1
        except ValueError:
            idx = len(self._buf)
        if size is not None and size > 0:
            idx = min(idx, size)
        out, self._buf = self._buf[:idx], self._buf[idx:]
        return out

    def read(self, size=4096):
        return self.read_nonblocking(size=size, timeout=None)

    # -- sending ------------------------------------------------------------
    def send(self, data):
        if isinstance(data, bytes):
            data = data.decode("utf-8", "replace")
        self._proc.write(data)
        self._log(data.encode("utf-8"))

    def sendline(self, line=""):
        self.send(line + "\\r\\n")

    def setecho(self, state):
        pass

    # -- lifecycle ----------------------------------------------------------
    def isalive(self):
        try:
            return self._proc.isalive()
        except Exception:
            return False

    def _keep_alive(self):
        pass

    def terminate(self, force=False):
        try:
            self._proc.terminate(force)
        except Exception:
            pass

    def kill(self, sig=None):
        try:
            self._proc.terminate(True)
        except Exception:
            pass

    def wait(self):
        try:
            return self._proc.wait()
        except Exception:
            return None

    def close(self, force=True):
        if getattr(self, "closed", False):
            return
        self._stop = True
        try:
            self._proc.close(force=force)
        except Exception:
            pass
        self.closed = True
        self.child_fd = -1
        self.ptyproc.closed = True
        self.ptyproc.fd = -1

'''
if marker in t:
    t = t.replace(marker, conpty_code + "\n" + marker)
    print("ConPTYSpawn class inserted")
else:
    print("marker not found")
open(p, "w", encoding="utf-8", newline="\n").write(t)
print("sagespawn.py saved")
