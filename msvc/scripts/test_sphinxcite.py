import os
import subprocess
import sys

d = r"D:\sn\sage-10.10\build\cp312\src\doc\latex\en\reference\spkg"
f = os.path.join(d, "spkg.tex")
t = open(f, encoding="utf-8", errors="replace").read()
if "sphinxcite fallback" not in t:
    marker = "\\usepackage{sphinxmessages}"
    assert marker in t
    t = t.replace(marker, marker + chr(10) + "% sphinxcite fallback" + chr(10) + "\\providecommand{\\sphinxcite}[1]{}", 1)
    open(f, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("patched tex")
else:
    print("already patched")
env = dict(os.environ)
env["PATH"] = r"D:\sn\winports\tex-alt\Library\miktex\texmfs\install\miktex\bin\x64;" + env.get("PATH", "")
proc = subprocess.run([sys.executable, r"D:\sn\winports\tex-alt\bin\latexmk_lite.py"],
                      cwd=d, env=env, capture_output=True, text=True)
print("rc:", proc.returncode)
print(proc.stdout[-2000:])
print("---stderr---")
print(proc.stderr[-2000:])
pdf = os.path.join(d, "spkg.pdf")
print("pdf exists:", os.path.exists(pdf), os.path.getsize(pdf) if os.path.exists(pdf) else 0)
