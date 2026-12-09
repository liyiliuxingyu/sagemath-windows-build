import subprocess
exe = r"C:\Windows\System32\cmd.exe"
variants = [
    '"C:/Windows/System32/cmd.exe" "/C" "echo hello"',
    '"C:/Windows/System32/cmd.exe" /C "echo hello"',
    'C:/Windows/System32/cmd.exe /C "echo hello"',
]
for v in variants:
    p = subprocess.run(v, shell=False, capture_output=True, timeout=60)
    print(repr(v), "-> rc", p.returncode, "out", repr(p.stdout[-80:]), "err", repr(p.stderr[-80:]), flush=True)
print("DONE", flush=True)
