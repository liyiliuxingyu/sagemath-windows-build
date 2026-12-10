p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage_docbuild\conf.py"
t = open(p, encoding="utf-8").read()
block = '''# [local native-Windows patch] the MiKTeX-based PDF toolchain (pdflatex) needs
# help with a few Sphinx-generated constructs and font maps: sphinxcite is
# used for citations without loading sphinxlatexindbibtoc, and MiKTeX does not
# activate the fontawesome7 map automatically.
if os.name == "nt":
    latex_elements["preamble"] = (
        "\\providecommand{\\sphinxcite}[1]{}\n"
        "\\renewcommand{\\sphinxcite}[1]{}\n"
        "\\pdfmapfile{+fontawesome7.map}\n"
    )'''
if block in t:
    t = t.replace(block + chr(10), "", 1)
    print("removed early block")
addition = '''
# [local native-Windows patch] The MiKTeX-based PDF toolchain (pdflatex) needs
# help with a few Sphinx-generated constructs and font maps.  This must come
# after the standard preamble is assembled above (the preamble is also extended
# by doc/en/reference/conf.py and reference_subdocument()).
if os.name == "nt":
    latex_elements["preamble"] = latex_elements.get("preamble", "") + (
        "\\providecommand{\\sphinxcite}[1]{}\n"
        "\\renewcommand{\\sphinxcite}[1]{}\n"
        "\\pdfmapfile{+fontawesome7.map}\n"
    )
'''
if "MiKTeX-based PDF toolchain (pdflatex) needs" not in t:
    t = t.rstrip() + chr(10) + addition
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("conf.py patched at end; has early block:", "used for citations without loading" in t)
