import json, subprocess, sys, os
docs = json.load(open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\docs_manuals.json"))
python = sys.executable
cmd = [python, "-u", r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_docs_batch.py", "pdf"] + docs
log = open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\docs_pdf_batch_all.log", "wb")
print("starting PDF batch for", len(docs), "manuals", flush=True)
rc = subprocess.call(cmd, stdout=log, stderr=subprocess.STDOUT, cwd=r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port")
print("PDF batch finished rc=", rc, flush=True)
