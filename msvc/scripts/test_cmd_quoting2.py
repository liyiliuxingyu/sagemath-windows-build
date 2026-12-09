import subprocess, os
env = dict(os.environ)
print("ComSpec:", env.get("ComSpec"))
tests = [
    ("list", ["C:/Windows/System32/cmd.exe", "/C", "echo hello"]),
    ("list2", ["C:\\Windows\\System32\\cmd.exe", "/C", "echo hello"]),
    ("str", '"C:/Windows/System32/cmd.exe" /C "echo hello"'),
    ("simple", ["cmd.exe", "/C", "echo hello"]),
]
for name, args in tests:
    p = subprocess.run(args, capture_output=True, timeout=60, env=env)
    print(name, "-> rc", p.returncode, "out", repr(p.stdout[-60:]), "err", repr(p.stderr[-80:]), flush=True)
print("DONE", flush=True)
