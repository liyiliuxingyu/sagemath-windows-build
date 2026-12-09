"""T20: build PDF documentation for all Sage manuals (resumable batches)."""
import glob
import os
import subprocess
import sys
import time

ROOT = r"D:\sn\sage-10.10"
DOCDIR = os.path.join(ROOT, "build", "cp312", "src", "doc")
PDFDIR = os.path.join(DOCDIR, "pdf")
LOGDIR = r"D:\sn\singular-port\docs_build"
LOG = os.path.join(LOGDIR, "pdf_all.log")
CHUNK = 1


def read_list(name):
    path = os.path.join(LOGDIR, name)
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def all_docs():
    seen = []
    for name in ("list_main.txt", "list_ref.txt"):
        for doc in read_list(name):
            if doc not in seen:
                seen.append(doc)
    # reference_top has no PDF target
    return [d for d in seen if d != "reference_top"]


def pdf_paths(doc):
    """Return the list of PDF files built for a manual.

    Output PDF filenames are document titles (e.g. ca/intro ->
    TutorialdeSage.pdf), so look for any *.pdf below the manual's directory.
    """
    d = os.path.join(PDFDIR, doc)
    if not os.path.isdir(d):
        return []
    found = []
    for root, _dirs, files in os.walk(d):
        for f in files:
            if f.endswith(".pdf"):
                found.append(os.path.join(root, f))
    return found


def has_pdf(doc):
    return bool(pdf_paths(doc))


def pdf_path(doc):
    found = pdf_paths(doc)
    return found[0] if found else os.path.join(PDFDIR, doc, "MISSING.pdf")


def log(msg):
    line = "[%s] %s" % (time.strftime("%H:%M:%S"), msg)
    print(line, flush=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(line + chr(10))


def main():
    docs = all_docs()
    log("total manuals: %d" % len(docs))
    built = [d for d in docs if has_pdf(d)]
    log("already built: %d (%s)" % (len(built), ", ".join(built) if len(built) < 10 else "..."))
    failed = set()
    while True:
        pending = [d for d in docs if d not in built and d not in failed]
        if not pending:
            break
        chunk = pending[:CHUNK]
        log("chunk: %s" % ", ".join(chunk))
        t0 = time.time()
        proc = subprocess.run(
            [sys.executable, "-u", r"D:/sn/singular-port/build_docs_batch.py", "pdf"] + chunk,
            cwd=ROOT, text=True,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(proc.stdout)
        log("chunk finished rc=%d in %.0fs" % (proc.returncode, time.time() - t0))
        chunk_built = []
        for d in chunk:
            ok = has_pdf(d)
            log("  %-40s %s" % (d, "OK" if ok else "MISSING"))
            if not ok:
                failed.add(d)
            else:
                chunk_built.append(d)
        built = [d for d in docs if has_pdf(d)]
        log("progress: %d/%d built, %d failed" % (len(built), len(docs), len(failed)))
    if failed:
        log("FAILED DOCS (%d): %s" % (len(failed), ", ".join(sorted(failed))))
    else:
        log("ALL PDF BUILT: %d manuals" % len(docs))
    return 0


if __name__ == "__main__":
    sys.exit(main())
