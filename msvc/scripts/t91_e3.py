import sys, os, importlib.util
import sage.libs.gap.util as u
print("util imported", flush=True)
mark_addr, err_addr = [int(x) for x in u._callback_addresses()]
data = u._native_bootstrap_data()
argv = ["sage", "-A", "-l", u.kernel_info()[2], "-m", "64m", "-q", "-E",
        "--nointeract", "-x", "4096",
        os.path.join(r"D:\sn\sage-10.10\src\sage\libs\gap", "sage.gaprc")]
spec = importlib.util.spec_from_file_location("sage_native_bootstrap", r"D:\sn\sage-10.10\src\sage\libs\gap\_native_bootstrap.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
print("bootstrap loaded", flush=True)
print("calling from Cython helper...", flush=True)
r = u._run_bootstrap(mod.initialize, argv, mark_addr, err_addr)
print("returned", r, flush=True)
print("eval via Cython helper?", flush=True)
mod.eval_string(data["reset_cmd"].encode())
u.finish_gap_initialization()
print("eval 1+1:", u.gap_eval("1+1;"), flush=True)
print("DONE", flush=True)
