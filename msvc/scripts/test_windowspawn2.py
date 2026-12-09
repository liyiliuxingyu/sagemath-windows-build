import sys, os, time, shlex
print("import expect", flush=True)
from sage.interfaces.expect import WindowsSpawn
gap = r"D:\sn\winports\gap-msvc\gap.exe"
root = "D:/sn/winports/gap/runtime/opt/gap-4.16.1"
sageg = r"D:\sn\sage-10.10\src\sage\ext_data\gap\sage.g"
cmd = gap + " -A -l " + root + " -b -p -T -E -m 64m " + sageg
env = dict(os.environ)
env["PATH"] = r"D:\sn\winports\gap-msvc;" + env.get("PATH", "")
env["TERM"] = "dumb"
s = WindowsSpawn(cmd, timeout=None, env=env, name="gap", echo=False)
print("spawned, pid", s.pid, flush=True)
time.sleep(5)
print("alive:", s.isalive(), flush=True)
try:
    s.expect("gap> ", timeout=30)
    print("PROMPT FOUND, before:", repr(s.before[-2000:]), flush=True)
except BaseException as e:
    print("EXPECT ERR:", type(e).__name__, str(e)[:300], flush=True)
print("alive2:", s.isalive(), flush=True)
try:
    raw = s.proc.stdout.read(4000) if s.proc.stdout else b""
    print("remaining stdout:", repr(raw[-2000:]), flush=True)
except BaseException as e:
    print("stdout read err:", e, flush=True)
print("returncode:", s.proc.poll(), flush=True)
print("DONE", flush=True)
