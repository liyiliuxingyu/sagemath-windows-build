
"""Build a batch of Sage documents in one process (one Sage import)."""
import os
import shutil
import sys
import time
import traceback

ROOT = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10"
DOCDIR = os.path.join(ROOT, "build", "cp312", "src", "doc")
os.environ.setdefault("SAGE_DOC", DOCDIR)
os.environ.setdefault("SAGE_DOC_SRC", DOCDIR)
os.environ["SAGE_USE_CDNS"] = "yes"
os.environ.setdefault("SAGE_NUM_THREADS", "1")
os.makedirs(DOCDIR, exist_ok=True)

LOGDIR = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\docs_build"
os.makedirs(LOGDIR, exist_ok=True)

# make src/sage_docbuild importable (build-docs.py puts src at the end of
# sys.path; do the same so that the installed 'sage' package wins)
SRC = os.path.join(ROOT, "src")
while SRC in sys.path:
    sys.path.remove(SRC)
sys.path.append(SRC)

# light import: sage.all is imported inside main() only when building
from pathlib import Path
from sage_docbuild import __main__ as docmain
from sage_docbuild.__main__ import main

# Generating the documentation sources (bootstrap-docs.py) is expensive
# (minutes).  It is independent of the individual documents, so it is done
# once by the batch wrapper (SAGE_DOCBUILD_SKIP_SOURCES=1) and replaced by a
# no-op here; without the variable it is generated for this process once.
if os.environ.get("SAGE_DOCBUILD_SKIP_SOURCES") == "1":
    docmain.generate_doc_sources = lambda *args, **kwds: None
    print("skipping documentation source generation (already done)",
          flush=True)
else:
    docmain.generate_doc_sources(Path(DOCDIR))
    docmain.generate_doc_sources = lambda *args, **kwds: None
    print("documentation sources generated once for this batch", flush=True)


def localize_mathjax(html_root, since):
    """Rewrite freshly rebuilt HTML pages to use the local MathJax copy.

    This is the automatic version of offline_mathjax.py: after each manual is
    rebuilt, the pages with mtime newer than 'since' get their MathJax script
    URL replaced by a path relative to the manual's output directory.  The
    MathJax tree itself is copied once to html/_static/mathjax.
    """
    from sage.env import MATHJAX_DIR
    dst = os.path.join(html_root, "_static", "mathjax")
    if not os.path.isdir(dst):
        shutil.copytree(MATHJAX_DIR, dst)
    cdn = "https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"
    abs_path = os.path.join(MATHJAX_DIR, "tex-chtml.js")
    changed = 0
    for root, dirs, files in os.walk(html_root):
        dirs[:] = [d for d in dirs
                   if d not in ("_static", "_sources", ".doctrees")]
        for fn in files:
            if not fn.endswith(".html"):
                continue
            path = os.path.join(root, fn)
            try:
                if os.path.getmtime(path) < since:
                    continue
                with open(path, encoding="utf-8", errors="replace") as f:
                    text = f.read()
            except OSError:
                continue
            if cdn not in text and abs_path not in text:
                continue
            rel = os.path.relpath(dst, root).replace(os.sep, "/")
            rel = rel + "/tex-chtml.js"
            new = text.replace(cdn, rel).replace(abs_path, rel)
            try:
                with open(path, "w", encoding="utf-8", newline="") as f:
                    f.write(new)
                changed += 1
            except OSError:
                pass
    return changed


def build_one(doc, fmt, logpath):
    # [T21] plots can be enabled with SAGE_DOCS_PLOTS=1
    argv = ["--use-cdns", "--no-prune-empty-dirs"]
    if not os.environ.get("SAGE_DOCS_PLOTS"):
        argv.append("--no-plot")
    argv += ["--keep-going", "--source", DOCDIR, "-o", DOCDIR, doc, fmt]
    t0 = time.time()
    rc, err = 0, ""
    saved_argv = sys.argv
    sys.argv = ["build-docs"] + argv
    try:
        main()
    except SystemExit as e:
        code = e.code
        rc = 0 if code in (None, 0) else (code if isinstance(code, int) else 1)
        err = "SystemExit(%r)" % (code,)
    except BaseException as e:  # noqa: BLE001 - log and continue with next doc
        rc = 1
        err = "%s: %s" % (type(e).__name__, e)
        with open(logpath, "a", encoding="utf-8", errors="replace") as f:
            f.write("TRACEBACK while building %s (%s)\n" % (doc, fmt))
            traceback.print_exc(file=f)
    finally:
        sys.argv = saved_argv
    if (rc == 0 and fmt == "html"
            and os.environ.get("SAGE_DOCS_OFFLINE_MATHJAX", "1") != "0"):
        try:
            html_root = os.path.join(DOCDIR, "html")
            n = localize_mathjax(html_root, t0 - 5)
            if n:
                print("  localized MathJax in %d pages" % n, flush=True)
        except Exception:
            traceback.print_exc()
    return rc, err, time.time() - t0


def main_batch():
    fmt = sys.argv[1]
    docs = sys.argv[2:]
    logpath = os.path.join(LOGDIR, fmt + "_batch.log")
    print("batch %s: %d docs (pid %d)" % (fmt, len(docs), os.getpid()),
          flush=True)
    fails = []
    for i, doc in enumerate(docs, 1):
        rc, err, dt = build_one(doc, fmt, logpath)
        line = "[%d/%d] %-40s %-5s %7.1fs %s" % (
            i, len(docs), doc, "ok" if rc == 0 else "FAIL", dt, err)
        print(line, flush=True)
        with open(logpath, "a", encoding="utf-8", errors="replace") as f:
            f.write(line + "\n")
        if rc != 0:
            fails.append(doc)
    print("BATCH_FAILURES %d %s" % (len(fails), fails), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main_batch())
