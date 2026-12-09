from sage.all import libgap
print("libgap ok", flush=True)
tests = [
  ('IsExecutableFile("C:/Windows/System32/cmd.exe")', 'libgap.eval("IsExecutableFile(\\"C:/Windows/System32/cmd.exe\\");")'),
  ('Filename', 'libgap.eval("Filename(\\"C:/Windows/System32\\", \\"cmd.exe\\");")'),
  ('DirectoriesSystemPrograms', 'libgap.eval("DirectoriesSystemPrograms();")'),
  ('GAPInfo.DirectoriesPrograms', 'libgap.eval("GAPInfo.DirectoriesPrograms;")'),
]
for name, code in tests:
    print("TEST", name, flush=True)
    try:
        r = eval(code)
        print("  ->", r, flush=True)
    except BaseException as e:
        print("  raised:", type(e).__name__, str(e)[:150], flush=True)
print("DONE", flush=True)
