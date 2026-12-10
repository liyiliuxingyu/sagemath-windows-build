
"""Re-run the documents that failed in previous docs batch logs."""
import os
import re
import subprocess
import sys

HERE = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port"
LOGDIR = os.path.join(HERE, "docs_build")
BATCH = os.path.join(HERE, "build_docs_batch.py")
ROOT = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10"


def failed_docs(logname):
    path = os.path.join(LOGDIR, logname)
    docs = []
    if not os.path.exists(path):
        return docs
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            m = re.match(r"\[\d+/\d+\]\s+(\S+)\s+FAIL", line)
            if m:
                doc = m.group(1)
                if doc not in docs:
                    docs.append(doc)
    return docs


def main():
    fmt = sys.argv[1]
    docs = failed_docs(fmt + "_batch.log")
    print("re-running %d failed %s docs: %s" % (len(docs), fmt, docs),
          flush=True)
    if not docs:
        return 0
    # chunks of 4 to bound memory
    for i in range(0, len(docs), 4):
        chunk = docs[i:i + 4]
        cmd = [sys.executable, "-u", BATCH, fmt] + chunk
        p = subprocess.run(cmd, cwd=ROOT)
        if p.returncode != 0:
            print("chunk failed:", chunk, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
