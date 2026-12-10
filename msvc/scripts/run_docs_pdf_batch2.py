import json, subprocess, sys, os, glob, shutil
ROOT = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10"
DOCDIR = os.path.join(ROOT, "build", "cp312", "src", "doc")
LATEX = os.path.join(DOCDIR, "latex")
docs = json.load(open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\docs_manuals.json"))
python = sys.executable

# remove stale auxiliary files so that lualatex starts from a clean state
AUX = ("*.aux", "*.toc", "*.out", "*.idx", "*.ind", "*.ilg", "*.log", "*.fls",
       "*.fdb_latexmk", "*.xdv", "*.pdf", "*.bbl", "*.blg", "*.lof", "*.lot",
       "*.nav", "*.snm", "*.vrb", "*.run.xml", "*-blx.bib")
removed = 0
for doc in docs:
    d = os.path.join(LATEX, *doc.split("/"))
    if not os.path.isdir(d):
        continue
    for pat in AUX:
        for f in glob.glob(os.path.join(d, pat)):
            try:
                os.remove(f)
                removed += 1
            except OSError:
                pass
print("removed stale aux files:", removed, flush=True)

env = dict(os.environ)
env["SAGE_DOCBUILD_SKIP_SOURCES"] = "1"
cmd = [python, "-u", r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_docs_batch.py", "pdf"] + docs
log = open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\docs_pdf_batch_all2.log", "wb")
print("starting PDF batch for", len(docs), "manuals", flush=True)
rc = subprocess.call(cmd, stdout=log, stderr=subprocess.STDOUT, cwd=r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port", env=env)
print("PDF batch finished rc=", rc, flush=True)
