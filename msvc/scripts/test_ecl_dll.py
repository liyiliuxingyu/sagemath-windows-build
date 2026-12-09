import ctypes, os
os.environ["PATH"] = r"D:\sn\winports\ecl;" + os.environ.get("PATH", "")
try:
    ctypes.WinDLL(r"D:\sn\winports\ecl\ecl.dll")
    print("ecl.dll loads OK")
except OSError as e:
    print("ecl.dll FAIL:", e)
