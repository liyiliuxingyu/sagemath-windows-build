import subprocess, os
gap = r"D:\sn\winports\gap-msvc\gap.exe"
root = "D:/sn/winports/gap/runtime/opt/gap-4.16.1"
env = dict(os.environ)
env["PATH"] = r"D:\sn\winports\gap-msvc;" + env.get("PATH", "")
for opts in (["-A", "-q", "-b", "-E", "-l", root], ["-q", "-b", "-E", "-l", root], ["-A", "-q", "-b", "-E", "-l", root, "--nointeract"]):
    p = subprocess.run([gap] + opts, input=b"quit;\n", capture_output=True, timeout=90, env=env, cwd=r"D:\sn\winports\gap-msvc")
    print(opts[:3], "rc=", p.returncode, "out=", repr(p.stdout[-80:]), "err=", repr(p.stderr[-120:]), flush=True)
print("DONE", flush=True)
