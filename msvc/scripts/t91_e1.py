import sys, threading, os, importlib.util
import sage.libs.gap.util as u
print("util imported", flush=True)
addrs = u._callback_addresses()
mark_addr, err_addr = int(addrs[0]), int(addrs[1])
data = u._native_bootstrap_data()
argv = ["sage", "-A", "-l", u.kernel_info()[2], "-m", "64m", "-q", "-E",
        "--nointeract", "-x", "4096"]
gaprc = os.path.join(r"D:\sn\sage-10.10\src\sage\libs\gap", "sage.gaprc")
argv.append(gaprc)
spec = importlib.util.spec_from_file_location("sage_native_bootstrap", r"D:\sn\sage-10.10\src\sage\libs\gap\_native_bootstrap.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
print("bootstrap loaded", flush=True)

def run():
    print("thread: init", flush=True)
    mod.initialize(argv, mark_addr, err_addr)
    print("thread: init ok", flush=True)
    mod.eval_string(data["reset_cmd"].encode())
    print("thread: eval ok", flush=True)

threading.stack_size(64 * 1024 * 1024)
t = threading.Thread(target=run)
t.start()
t.join()
print("script done", flush=True)
