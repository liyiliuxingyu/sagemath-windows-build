"""Classify the 35 unbuilt Cython modules of the Windows port (T10)."""
import os
import re

SRC = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src"
BUILD = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312"
OUT = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\unbuilt_modules_classified.md"

built = set()
for root, dirs, files in os.walk(BUILD):
    for f in files:
        if f.endswith(".pyd") or f.endswith(".so"):
            built.add(os.path.relpath(os.path.join(root, f), BUILD).replace("\\", "/"))

unbuilt = []
for root, dirs, files in os.walk(os.path.join(SRC, "sage")):
    for f in files:
        if not f.endswith(".pyx"):
            continue
        rel = os.path.relpath(os.path.join(root, f), SRC).replace("\\", "/")
        base = rel[:-4]
        if not any(("src/" + base + ext) in built for ext in
                   (".cp312-win_amd64.pyd", ".pyd", ".cp312-win_amd64.so")):
            unbuilt.append(rel)

GAP_PAT = re.compile(r"libgap|sage\.libs\.gap|gap_wrapper|gap_element")
ECL_PAT = re.compile(r"libs\.ecl|maxima_lib")
POSIX_PAT = re.compile(r"posix\.|from posix|cimport.*posix|sagespawn|pselect|os\.fork|pty")
OPT_LIBS = {
    "coxeter3": r"coxeter3", "libbraiding": r"braiding",
    "libhomfly": r"homfly", "lcalc": r"lcalc", "libecm": r"ecm",
    "sirocco": r"sirocco", "mcqd": r"mcqd", "rankwidth": r"rankwidth",
    "givaro": r"givaro", "pbori": r"pbori", "palp": r"palp",
    "linbox": r"linbox", "fflas": r"fflas", "gsl": r"gsl",
}
VARIANT = re.compile(r"matrix_(cyclo_dense|modn_dense_(float|double)|rational_sparse)|"
                     r"padic_relaxed_element|polynomial_zz_pex|enumeration_mod_permgroup|"
                     r"autgroup_can_label|codecan|reflection_group|palp_normal_form")

rows = []
for rel in sorted(unbuilt):
    path = os.path.join(SRC, rel.replace("/", os.sep))
    try:
        text = open(path, encoding="utf-8", errors="replace").read()
    except OSError:
        text = ""
    hits = []
    if GAP_PAT.search(text):
        hits.append("GAP")
    if ECL_PAT.search(text):
        hits.append("ECL/Maxima")
    if POSIX_PAT.search(text):
        hits.append("POSIX")
    for name, pat in OPT_LIBS.items():
        if re.search(pat, text):
            hits.append(name)
    if not hits:
        if VARIANT.search(rel):
            hits.append("platform/variant")
        elif "systems" in rel or "misc/sage_ostools" in rel:
            hits.append("POSIX")
        else:
            hits.append("unknown")
    # what does the directory meson.build say?
    meson = os.path.join(os.path.dirname(path), "meson.build")
    basename = os.path.basename(rel)[:-4]
    mentions = False
    if os.path.exists(meson):
        mt = open(meson, encoding="utf-8", errors="replace").read()
        mentions = ("'" + basename + "': files('" + basename + ".pyx')") in mt
    rows.append((rel, sorted(set(hits)), mentions))

with open(OUT, "w", encoding="utf-8") as f:
    f.write("# Unbuilt Cython modules classification (T10)\n\n")
    f.write("| # | module | reason (evidence from source imports) | declared in dir meson.build |\n")
    f.write("|---|---|---|---|\n")
    for i, (rel, hits, mentions) in enumerate(rows, 1):
        f.write("| %d | %s | %s | %s |\n" % (i, rel, ", ".join(hits), "yes" if mentions else "no"))
    f.write("\nTotal: %d unbuilt modules.\n" % len(rows))
print("wrote", OUT, "rows:", len(rows))
for rel, hits, mentions in rows:
    print("%-60s %-30s meson=%s" % (rel, ",".join(hits), mentions))
