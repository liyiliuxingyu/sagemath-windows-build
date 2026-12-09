from winpty import PtyProcess
import time
p = PtyProcess.spawn(r'cmd.exe /c "echo hello-pywinpty"', dimensions=(24, 80))
time.sleep(2)
out = ""
try:
    out = p.read(4096)
except EOFError:
    out = "<EOF>"
print("read:", repr(out))
print("alive:", p.isalive() if hasattr(p, "isalive") else "?")
p.close(force=True)
print("PYWINPTY_OK" if "hello-pywinpty" in str(out) else "PYWINPTY_PARTIAL")
