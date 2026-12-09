from winpty import PtyProcess
print("import OK")
p = PtyProcess.spawn(r'cmd.exe /c "echo hello-pywinpty"', dimensions=(24, 80))
out = b""
import time
deadline = time.time() + 15
while time.time() < deadline:
    if p.isalive() and p.read(1024, block=False):
        pass
    time.sleep(0.2)
try:
    data = p.read(4096)
    print("read:", data)
except EOFError:
    print("EOF")
print("exit:", p.exitstatus if hasattr(p, "exitstatus") else "n/a")
p.close(force=True)
print("PYWINPTY_TEST_DONE")
