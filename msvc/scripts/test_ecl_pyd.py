import ctypes, os, importlib.util
p = r"D:\sn\sage-10.10\build\cp312\src\sage\libs\ecl.cp312-win_amd64.pyd"
print("pyd exists:", os.path.exists(p))
try:
    ctypes.WinDLL(p)
    print("pyd load OK")
except OSError as e:
    print("pyd load FAIL:", e)
# try import via spec
spec = importlib.util.spec_from_file_location("ecl_direct", p)
mod = importlib.util.module_from_spec(spec)
try:
    spec.loader.exec_module(mod)
    print("spec exec OK")
except Exception as e:
    print("spec exec FAIL:", type(e).__name__, e)
