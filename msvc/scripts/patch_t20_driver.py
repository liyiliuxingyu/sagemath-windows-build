p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t20_pdf_all.py"
t = open(p, encoding="utf-8").read()
start = t.find("def main():")
end = t.find(chr(10) + chr(10) + "if __name__")
new = '''def main():
    docs = all_docs()
    log("total manuals: %d" % len(docs))
    built = [d for d in docs if os.path.exists(pdf_path(d))]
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
            [sys.executable, "-u", r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_docs_batch.py", "pdf"] + chunk,
            cwd=ROOT, text=True,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(proc.stdout)
        log("chunk finished rc=%d in %.0fs" % (proc.returncode, time.time() - t0))
        chunk_built = []
        for d in chunk:
            ok = os.path.exists(pdf_path(d))
            log("  %-40s %s" % (d, "OK" if ok else "MISSING"))
            if not ok:
                failed.add(d)
            else:
                chunk_built.append(d)
        built = [d for d in docs if os.path.exists(pdf_path(d))]
        log("progress: %d/%d built, %d failed" % (len(built), len(docs), len(failed)))
    if failed:
        log("FAILED DOCS (%d): %s" % (len(failed), ", ".join(sorted(failed))))
    else:
        log("ALL PDF BUILT: %d manuals" % len(docs))
    return 0
'''
if "FAILED DOCS" not in t:
    t = t[:start] + new + t[end:]
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("T20 driver patched (skip failed)")
else:
    print("already")
