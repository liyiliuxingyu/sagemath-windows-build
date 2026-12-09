import os
import subprocess
import sys

d = r"D:\sn\sage-10.10\build\cp312\src\doc\latex\en\reference\spkg"
env = dict(os.environ)
env["PATH"] = r"D:\sn\winports\tex-alt\Library\miktex\texmfs\install\miktex\bin\x64;" + env.get("PATH", "")
env["SAGE_LATEX_ENGINE"] = "pdflatex"
proc = subprocess.run([sys.executable, r"D:\sn\winports\tex-alt\bin\latexmk_lite.py"],
                      cwd=d, env=env, capture_output=True, text=True)
print("rc:", proc.returncode)
print(proc.stdout[-3000:])
pdf = os.path.join(d, "spkg.pdf")
print("pdf exists:", os.path.exists(pdf), os.path.getsize(pdf) if os.path.exists(pdf) else 0)
