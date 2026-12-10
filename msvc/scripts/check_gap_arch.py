import subprocess, os
gap = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\gap.exe"
root = "D:/sn/winports/gap/runtime/opt/gap-4.16.1"
env = dict(os.environ)
p = subprocess.run([gap, "-A", "-q", "-b", "-E", "-l", root], input=b'Print(GAPInfo.KernelInfo.GAP_ARCHITECTURE, "\\n"); quit;\\n', capture_output=True, timeout=120, env=env, cwd=r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc")
print("rc:", p.returncode)
print("out:", p.stdout.decode("utf-8", "replace")[-500:])
