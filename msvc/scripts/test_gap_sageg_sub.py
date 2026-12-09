import subprocess, os
gap = r"D:\sn\winports\gap-msvc\gap.exe"
root = "D:/sn/winports/gap/runtime/opt/gap-4.16.1"
sageg = r"D:\sn\sage-10.10\src\sage\ext_data\gap\sage.g"
cmd = [gap, "-A", "-l", root, "-b", "-p", "-T", "-E", "-m", "64m", sageg]
env = dict(os.environ)
env["PATH"] = r"D:\sn\winports\gap-msvc;" + env.get("PATH", "")
p = subprocess.run(cmd, input=b"1+1;\nquit;\n", capture_output=True, timeout=120, env=env)
print("RC:", p.returncode, flush=True)
out = p.stdout.decode("utf-8", "replace")
err = p.stderr.decode("utf-8", "replace")
print("STDOUT tail:", repr(out[-1500:]), flush=True)
print("STDERR tail:", repr(err[-1500:]), flush=True)
