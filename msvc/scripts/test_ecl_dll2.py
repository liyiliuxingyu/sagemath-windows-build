import ctypes, os
print("PATH has ecl:", [p for p in os.environ.get("PATH", "").split(";") if "ecl" in p.lower()])
for name in (r"D:\sn\winports\ecl\Library\bin\libgmp-10.dll", r"D:\sn\winports\ecl\ecl.dll"):
    try:
        ctypes.WinDLL(name)
        print("load OK:", name)
    except OSError as e:
        print("FAIL:", name, e)
