import sys, time, ctypes
sys.path.insert(0, r"D:\sn\winports")
import conpty
from conpty import ConPtySpawn, _k32, wt
p = ConPtySpawn(r'cmd.exe /c "echo hello-conpty"', cols=120, rows=30)
time.sleep(1.5)
avail = wt.DWORD(0)
ok = _k32.PeekNamedPipe(p._h_out_r, None, 0, None, ctypes.byref(avail), None)
print("peek ok:", ok, "avail:", avail.value, "err:", ctypes.get_last_error())
data = p.read_nowait()
print("data:", data)
code = p.wait(timeout=5)
print("exit:", code)
p.close()
