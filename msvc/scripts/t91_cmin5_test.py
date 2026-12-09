import os, sys
os.add_dll_directory(r"D:\sn\winports\gap-msvc")
sys.path.insert(0, r"D:\sn\singular-port")
import sage.libs.gap.util as u
print("util imported", flush=True)
mark, err = [int(x) for x in u.callback_addresses()]
print("callbacks:", mark, err, flush=True)
import t91_cmin5
argv = ["sage", "-A", "-l", u.kernel_info()[2], "-m", "64m", "-q", "-E",
        "--nointeract", "-x", "4096",
        r"D:\sn\sage-10.10\src\sage\libs\gap\sage.gaprc"]
print("calling cmin5.run with real callbacks...", flush=True)
t91_cmin5.run(argv, mark, err)
print("init ok", flush=True)
r = t91_cmin5.eval_string("1+1;")
print("eval ptr:", r, flush=True)
r2 = t91_cmin5.eval_string("2+2;")
print("eval2 ptr:", r2, flush=True)
print("DONE", flush=True)
