import subprocess, os
gp = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\gp.exe"
cmd = [gp, "--fast", "--emacs", "--quiet", "--stacksize", "10000000"]
env = dict(os.environ)
p = subprocess.run(cmd, input=b"2+2\nquit\n", capture_output=True, timeout=60, env=env)
print("RC:", p.returncode, flush=True)
print("OUT:", repr(p.stdout[:800]), flush=True)
print("ERR:", repr(p.stderr[:800]), flush=True)
