import subprocess
gp = r"D:\sn\winports\pari-gcc\gp.exe"
variants = [
    ["--fast", "--quiet", "--stacksize", "10000000"],
    ["--fast", "--emacs", "--quiet", "--stacksize", "10000000"],
    ["-q", "-s", "10000000"],
    [],
]
for v in variants:
    try:
        p = subprocess.run([gp] + v, input=b"2+2\n", capture_output=True, timeout=30, cwd=r"D:\sn\winports\pari-gcc")
        out = p.stdout
        print(v, "RC:", p.returncode, "OUT:", repr(out[:200]), flush=True)
    except Exception as e:
        print(v, "ERR", e, flush=True)
