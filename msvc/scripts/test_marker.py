import os
import subprocess
import sys

d = r"D:\sn\sage-10.10\build\cp312\src\doc\latex\en\reference\spkg"
f = os.path.join(d, "spkg.tex")
t = open(f, encoding="utf-8", errors="replace").read()
if "SPHINXCITE-PATCH-ACTIVE" not in t:
    t = t.replace("\\providecommand{\\sphinxcite}[1]{}",
                  "\\providecommand{\\sphinxcite}[1]{}" + chr(10) + "\\typeout{SPHINXCITE-PATCH-ACTIVE}")
    open(f, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("marker added")
env = dict(os.environ)
env["PATH"] = r"D:\sn\winports\tex-alt\Library\miktex\texmfs\install\miktex\bin\x64;" + env.get("PATH", "")
proc = subprocess.run([os.path.join(env["PATH"].split(";")[0], "pdflatex.exe"),
                       "-interaction=nonstopmode", "-halt-on-error", "-file-line-error", "spkg.tex"],
                      cwd=d, env=env, capture_output=True, text=True)
print("rc:", proc.returncode)
print(proc.stdout[-1200:])
log = open(os.path.join(d, "spkg.log"), encoding="utf-8", errors="replace").read()
print("marker in log:", "SPHINXCITE-PATCH-ACTIVE" in log)
i = log.rfind("SPHINXCITE-PATCH-ACTIVE")
print(log[max(0, i-100):i+100] if i >= 0 else "no marker")
