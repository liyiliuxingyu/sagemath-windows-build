
"""Run the document builds in chunks of fresh processes (bounded memory)."""
import os
import subprocess
import sys

ROOT = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10"
HERE = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port"
LOGDIR = os.path.join(HERE, "docs_build")
BATCH = os.path.join(HERE, "build_docs_batch.py")
CHUNK = 8


def read_docs(path):
    with open(path, encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def main():
    fmt = sys.argv[1]          # inventory | html
    listfile = sys.argv[2]     # file with document names
    docs = read_docs(listfile)
    if len(sys.argv) > 3:
        CHUNK = int(sys.argv[3])
    os.makedirs(LOGDIR, exist_ok=True)
    allfails = []
    nchunks = (len(docs) + CHUNK - 1) // CHUNK
    for ci in range(nchunks):
        chunk = docs[ci * CHUNK:(ci + 1) * CHUNK]
        print("=== %s chunk %d/%d: %s ===" % (fmt, ci + 1, nchunks, chunk),
              flush=True)
        cmd = [sys.executable, "-u", BATCH, fmt] + chunk
        p = subprocess.run(cmd, cwd=ROOT)
        if p.returncode != 0:
            allfails.extend(chunk)
    with open(os.path.join(LOGDIR, fmt + "_failed_docs.txt"), "w",
              encoding="utf-8") as f:
        f.write("\n".join(allfails) + "\n")
    print("MASTER_DONE %s failures=%d %s" % (fmt, len(allfails), allfails),
          flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
