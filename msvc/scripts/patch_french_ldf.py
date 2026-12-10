p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\tex-alt\Library\miktex\texmfs\install\tex\generic\babel-french\french.ldf"
t = open(p, encoding="utf-8", errors="replace").read()
old = "\\newif\\ifFBNewTemplates\n\\let\\bbl@tempa\\relax\n\\ifLaTeXe"
new = ("\\newif\\ifFBNewTemplates\n\\let\\bbl@tempa\\relax\n"
       "% [local native-Windows port] old LaTeX kernel: no document metadata\n"
       "\\providecommand\\IfDocumentMetadataT[1]{}\n"
       "\\ifLaTeXe")
if "local native-Windows port" in t:
    print("already patched")
elif old in t:
    open(p, "w", encoding="utf-8", errors="replace", newline="\n").write(t.replace(old, new, 1))
    print("french.ldf patched")
else:
    print("pattern not found")
