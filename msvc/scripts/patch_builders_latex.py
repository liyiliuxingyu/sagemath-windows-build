BS = chr(92)
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage_docbuild\builders.py"
t = open(p, encoding="utf-8").read()

helper = (
    "def _inject_windows_latex_preamble(output_dir):\n"
    "    \"\"\"[local native-Windows patch] Add the few constructs that the\n"
    "    MiKTeX-based pdflatex toolchain needs (sphinxcite fallback for citations\n"
    "    and the fontawesome7 font map).\"\"\"\n"
    "    import glob\n"
    "    marker = '% [local native-Windows patch] windows latex preamble'\n"
    "    inject = (\n"
    "        marker + chr(10)\n"
    "        + '" + BS*2 + "providecommand{" + BS*2 + "sphinxcite}[1]{}' + chr(10)\n"
    "        + '" + BS*2 + "renewcommand{" + BS*2 + "sphinxcite}[1]{}' + chr(10)\n"
    "        + '" + BS*2 + "pdfmapfile{+fontawesome7.map}' + chr(10)\n"
    "    )\n"
    "    for tex in glob.glob(os.path.join(str(output_dir), '*.tex')):\n"
    "        try:\n"
    "            text = open(tex, encoding='utf-8', errors='replace').read()\n"
    "        except OSError:\n"
    "            continue\n"
    "        if marker in text:\n"
    "            continue\n"
    "        needle = '" + BS*2 + "usepackage{sphinxmessages}'\n"
    "        if needle in text:\n"
    "            text = text.replace(needle, needle + chr(10) + inject, 1)\n"
    "        else:\n"
    "            text = text.replace('" + BS*2 + "begin{document}', inject + '" + BS*2 + "begin{document}', 1)\n"
    "        with open(tex, 'w', encoding='utf-8', newline='') as f:\n"
    "            f.write(text)\n"
    "\n\n"
)
if "_inject_windows_latex_preamble" not in t:
    marker = "class DocBuilder():"
    idx = t.find(marker)
    assert idx > 0
    t = t[:idx] + helper + t[idx:]
    print("helper inserted")
else:
    print("helper already present")

old = '                logger.warning(f"LaTeX files can be found in {output_dir}.")'
new = old + "\n                if os.name == 'nt':\n                    _inject_windows_latex_preamble(output_dir)"
if "_inject_windows_latex_preamble(output_dir)" not in t:
    assert old in t
    t = t.replace(old, new, 1)
    print("call inserted")
else:
    print("call already present")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("done")
