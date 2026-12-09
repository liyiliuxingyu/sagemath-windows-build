import os
import subprocess

d = r"D:\sn\sage-10.10\build\cp312\src\doc\latex\en\reference\spkg"
f = os.path.join(d, "spkg.tex")
t = open(f, encoding="utf-8", errors="replace").read()
old = "\\providecommand{\\sphinxcite}[1]{}"
new = "\\providecommand{\\sphinxcite}[1]{}" + chr(10) + "\\renewcommand{\\sphinxcite}[1]{}"
if "\\renewcommand{\\sphinxcite}" not in t:
    t = t.replace(old, new, 1)
    open(f, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("renewcommand added")
env = dict(os.environ)
texbin = r"D:\sn\winports\tex-alt\Library\miktex\texmfs\install\miktex\bin\x64"
env["PATH"] = texbin + ";" + env.get("PATH", "")
proc = subprocess.run([os.path.join(texbin, "pdflatex.exe"), "-interaction=nonstopmode",
                       "-halt-on-error", "-file-line-error", "spkg.tex"],
                      cwd=d, env=env, capture_output=True, text=True)
print("rc:", proc.returncode)
print(proc.stdout[-1500:])
pdf = os.path.join(d, "spkg.pdf")
print("pdf exists:", os.path.exists(pdf), os.path.getsize(pdf) if os.path.exists(pdf) else 0)
