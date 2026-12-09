import sys, time
print("import expect", flush=True)
from sage.interfaces.expect import WindowsSpawn
gap = r"D:\sn\winports\gap-msvc\gap.exe"
root = "D:/sn/winports/gap/runtime/opt/gap-4.16.1"
sageg = r"D:\sn\sage-10.10\src\sage\ext_data\gap\sage.g"
cmd = [gap, "-A", "-l", root, "-b", "-p", "-T", "-E", "-m", "64m", sageg]
print("spawn:", cmd, flush=True)
s = WindowsSpawn(cmd)
time.sleep(3)
print("alive:", s.isalive(), flush=True)
try:
    out = s.read_nonblocking(size=8000, timeout=15)
    print("READ:", repr(out[-3000:]), flush=True)
except BaseException as e:
    print("READ ERR:", type(e).__name__, str(e)[:200], flush=True)
print("alive after read:", s.isalive(), flush=True)
try:
    s.sendline("1+1;")
    time.sleep(2)
    out2 = s.read_nonblocking(size=8000, timeout=10)
    print("READ2:", repr(out2[-2000:]), flush=True)
except BaseException as e:
    print("READ2 ERR:", type(e).__name__, str(e)[:300], flush=True)
print("alive after cmd:", s.isalive(), flush=True)
print("DONE", flush=True)
