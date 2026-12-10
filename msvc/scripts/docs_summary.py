
"""Summarise the built documentation (manuals with index.html + failures)."""
import os
import re

DOCDIR = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src\doc"
HTML = os.path.join(DOCDIR, "html")
LOGDIR = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\docs_build"

def manuals(root):
    out = []
    for dirpath, dirnames, filenames in os.walk(root):
        if "index.html" in filenames:
            out.append(os.path.relpath(dirpath, root).replace("\\", "/"))
        # do not descend into generated static dirs
        dirnames[:] = [d for d in dirnames if d not in ("_static", "_sources", "genindex")]
    return sorted(out)

def failures(logname):
    path = os.path.join(LOGDIR, logname)
    docs = []
    if not os.path.exists(path):
        return docs
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            m = re.match(r"\[\d+/\d+\]\s+(\S+)\s+FAIL", line)
            if m and m.group(1) not in docs:
                docs.append(m.group(1))
    return docs

def html_bytes(root):
    total = 0
    count = 0
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in ("_static", "_sources")]
        for fn in filenames:
            try:
                total += os.path.getsize(os.path.join(dirpath, fn))
                count += 1
            except OSError:
                pass
    return count, total

def main():
    if not os.path.isdir(HTML):
        print("no html output yet"); return
    ms = manuals(HTML)
    print("manuals with index.html: %d" % len(ms))
    for m in ms:
        print("  " + m)
    inv = os.path.join(DOCDIR, "inventory")
    invs = []
    for dirpath, dirnames, filenames in os.walk(inv):
        for fn in filenames:
            if fn == "objects.inv":
                invs.append(os.path.relpath(dirpath, inv).replace("\\", "/"))
    print("inventories: %d" % len(invs))
    print("inventory failures:", failures("inventory_batch.log"))
    for lg in ("html_batch.log", "html_all.log", "html_all2.log"):
        f = failures(lg)
        if f:
            print("html failures (%s): %s" % (lg, f))
    n, b = html_bytes(HTML)
    print("html files: %d, total %.1f MB" % (n, b / 1e6))

if __name__ == "__main__":
    main()
