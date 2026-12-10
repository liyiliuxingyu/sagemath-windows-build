p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage_docbuild\conf.py"
lines = open(p, encoding="utf-8").read().split(chr(10))
out = []
i = 0
removed = False
while i < len(lines):
    line = lines[i]
    if "the MiKTeX-based PDF toolchain (pdflatex) needs" in line and not removed:
        # delete this block until the closing "    )"
        while i < len(lines) and lines[i].strip() != ")":
            i += 1
        i += 1  # skip ")"
        removed = True
        continue
    out.append(line)
    i += 1
t = chr(10).join(out)
addition = '''
# [local native-Windows patch] The MiKTeX-based PDF toolchain (pdflatex) needs
# help with Sphinx-generated constructs and font maps.  This must come after
# the standard preamble is assembled above (it is also extended by
# doc/en/reference/conf.py and reference_subdocument()).
if os.name == "nt":
    latex_elements["preamble"] = latex_elements.get("preamble", "") + (
        "\\providecommand{\\sphinxcite}[1]{}\n"
        "\\renewcommand{\\sphinxcite}[1]{}\n"
        "\\pdfmapfile{+fontawesome7.map}\n"
    )
'''
if "helm with Sphinx-generated constructs" not in t:
    t = t.rstrip() + chr(10) + addition
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("removed early block:", removed)
print("has sphinxcite at end:", "helm with Sphinx-generated constructs" in t)
print("early marker remaining:", "used for citations without loading" in t)
