import os
import subprocess

d = r"D:\sn\sage-10.10\build\cp312\src\doc\latex\en\reference\spkg"
texbin = r"D:\sn\winports\tex-alt\Library\miktex\texmfs\install\miktex\bin\x64"
env = dict(os.environ)
env["PATH"] = texbin + ";" + env.get("PATH", "")
proc = subprocess.run([os.path.join(texbin, "pdflatex.exe"), "--enable-installer",
                       "-interaction=nonstopmode", "-halt-on-error", "-file-line-error", "spkg.tex"],
                      cwd=d, env=env, capture_output=True, text=True, timeout=1200)
print("rc:", proc.returncode)
print(proc.stdout[-2500:])
pdf = os.path.join(d, "spkg.pdf")
print("pdf exists:", os.path.exists(pdf))
