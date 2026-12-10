import json
import time

info = json.load(open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\capability_matrix.json", encoding="utf-8"))
present = sorted(set(info["present"]))
absent = sorted(set(info["absent"]))
errors = info.get("errors", [])

lines = []
lines.append("# Sage 10.10 native-Windows capability matrix")
lines.append("")
lines.append("Snapshot date: 2026-12-06")
lines.append("")
lines.append("Sage version: %s" % info["version"])
lines.append("")
lines.append("## Feature summary (sage.features)")
lines.append("")
lines.append("| metric | count |")
lines.append("|---|---|")
lines.append("| features defined | %d |" % info["count"])
lines.append("| present | %d |" % len(present))
lines.append("| absent | %d |" % len(absent))
lines.append("| probe errors | %d |" % len(errors))
lines.append("")
lines.append("## Present features (%d)" % len(present))
lines.append("")
lines.append(", ".join("`%s`" % n for n in present))
lines.append("")
lines.append("## Absent features (%d)" % len(absent))
lines.append("")
lines.append("| feature | note |")
lines.append("|---|---|")
notes = {
    "gap": "GAP 4.16.1 Windows build is MSYS2/Cygwin-based; libgap cannot be initialised in native Python (T02/T03 blocked)",
    "maxima": "available: Maxima 5.49.0 built with conda ECL and wired into maxima_lib (T05)",
}
for n in absent:
    note = ""
    for key, value in notes.items():
        if n.startswith(key) or key in n:
            note = value
            break
    lines.append("| %s | %s |" % (n, note))
if errors:
    lines.append("")
    lines.append("## Probe errors")
    lines.append("")
    for n, e in errors:
        lines.append("- %s: %s" % (n, e))

lines.append("")
lines.append("## Optional components status")
lines.append("")
lines.append("| component | status | evidence |")
lines.append("|---|---|---|")
lines.append("| ECL (libecl) | working | sage.libs.ecl imports; ecl_eval works (STATUS 55) |")
lines.append("| Maxima / maxima_lib | working | Maxima 5.49.0 built with ECL (181 fasls), maxima(1+1)=2, factor(x^2-1) (STATUS 69/70) |")
lines.append("| GAP / libgap | blocked | official Windows build depends on cygwin1.dll; GAP_Initialize hangs/crashes in native Python; artifacts backed up (STATUS 64/67) |")
lines.append("| ConPTY (interactive spawn) | working (opt-in) | WindowsConPTYSpawn in sage.interfaces.sagespawn, pywinpty backend (STATUS 66) |")
lines.append("| PDF documentation | partial | 3 manuals built; build_docs_batch inventory issues remain (STATUS 67) |")
lines.append("")
lines.append("## Doctest regression snapshot")
lines.append("")
lines.append("From T18_REGRESSION.md (core batch, 14 files): 4232 tests, 64 failures;")
lines.append("failure classes: AttributeError 19, NameError 12, ModuleNotFoundError 10,")
lines.append("KeyError 7, FileNotFoundError 6, ArithmeticError 3, RuntimeError 3, PariError 1,")
lines.append("ValueError 1, DeprecationWarning 1.")
lines.append("")
lines.append("## Task board")
lines.append("")
lines.append("30/34 tasks completed at snapshot time:")
lines.append("T01,T04,T06,T07,T08,T09,T10,T11,T12a-d,T13,T14,T15,T16,T17,T18,T20,T21,")
lines.append("T22,T23,T24,T25,T26,T27,T29,T30,T31,T05.")
lines.append("Open: T02/T03 (GAP runtime, blocked by MSYS2/Cygwin ABI), T28 (depends on T02),")
lines.append("T32 (this matrix - completed with this snapshot).")
lines.append("")
lines.append("## How to regenerate")
lines.append("")
lines.append("    call D:\\Users\\liyi\\Documents\\deepseek-harness\\sagemath\\sn\\singular-port\\env_sage_dev.bat")
lines.append("    cd /d D:\\Users\\liyi\\Documents\\deepseek-harness\\sagemath\\sn\\sage-10.10")
lines.append("    python D:\\Users\\liyi\\Documents\\deepseek-harness\\sagemath\\sn\\singular-port\\build_capability.py")
lines.append("    python D:\\Users\\liyi\\Documents\\deepseek-harness\\sagemath\\sn\\singular-port\\format_capability.py")
lines.append("")
open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\CAPABILITY_MATRIX.md", "w", encoding="utf-8", newline=chr(10)).write(chr(10).join(lines))
print("CAPABILITY_MATRIX.md written, absent:", len(absent), "present:", len(present))
