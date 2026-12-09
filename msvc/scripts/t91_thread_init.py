import sys, threading, ctypes, os, importlib.util
import sage.libs.gap.util as u
print("util imported (lazy)", flush=True)
addrs = u._callback_addresses()
mark_addr, err_addr = int(addrs[0]), int(addrs[1])
argv = ["sage", "-A", "-l", "D:/sn/winports/gap/runtime/opt/gap-4.16.1",
        "-m", "64m", "-q", "-E", "--nointeract", "-x", "4096",
        "D:/sn/sage-10.10/src/sage/libs/gap/sage.gaprc"]
spec = importlib.util.spec_from_file_location("sage_native_bootstrap", r"D:\sn\sage-10.10\src\sage\libs\gap\_native_bootstrap.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
print("bootstrap loaded", flush=True)

def run():
    print("thread: calling initialize", flush=True)
    mod.initialize(argv, mark_addr, err_addr)
    print("thread: initialize ok", flush=True)
    mod.eval_string("1+1;")
    print("thread: eval ok", flush=True)

threading.stack_size(64 * 1024 * 1024)
t = threading.Thread(target=run)
t.start()
t.join()
print("done", flush=True)
