import subprocess, os, sys
gap = r"D:\sn\winports\gap-msvc\gap.exe"
root = "D:/sn/winports/gap/runtime/opt/gap-4.16.1"
env = dict(os.environ)
env["PATH"] = r"D:\sn\winports\gap-msvc;" + env.get("PATH", "")
cases = {
    "quit": b"1+1;\nquit;\n",
    "eof": b"1+1;\n",
    "empty": b"",
    "error_then_quit": b"1/0;\nquit;\n",
    "double_quit": b"quit;\nquit;\n",
}
for name, data in cases.items():
    try:
        p = subprocess.run([gap, "-q", "-b", "-E", "-l", root], input=data,
                           capture_output=True, timeout=90, env=env, cwd=r"D:\sn\winports\gap-msvc")
        print("%-16s rc=%d out=%r err=%r" % (name, p.returncode, p.stdout[-100:], p.stderr[-100:]), flush=True)
    except Exception as e:
        print("%-16s EXC %s" % (name, e), flush=True)
print("DONE", flush=True)
