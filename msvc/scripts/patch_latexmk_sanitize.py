p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\tex-alt\bin\latexmk_lite.py"
t = open(p, encoding="utf-8").read()
if "sanitize_tex_files" not in t:
    func = '''

def sanitize_tex_files():
    """[local native-Windows patch] replace box-drawing characters with ASCII.

    MiKTeX/pdflatex has no font for U+2500-257F (they appear in tutorial
    console-output examples); a fatal LaTeX error breaks the whole manual.
    """
    table = {}
    for code in range(0x2500, 0x2580):
        table[code] = "+"
    for ch, repl in (("\u2500", "-"), ("\u2502", "|"), ("\u250c", "+"),
                     ("\u2510", "+"), ("\u2514", "+"), ("\u2518", "+"),
                     ("\u251c", "+"), ("\u2524", "+"), ("\u252c", "+"),
                     ("\u2534", "+"), ("\u253c", "+"), ("\u2501", "-"),
                     ("\u2503", "|"), ("\u250f", "+"), ("\u2513", "+"),
                     ("\u2517", "+"), ("\u251b", "+"), ("\u2523", "+"),
                     ("\u252b", "+"), ("\u2533", "+"), ("\u253b", "+"),
                     ("\u254b", "+"), ("\u2550", "="), ("\u2551", "|"),
                     ("\u2554", "+"), ("\u2557", "+"), ("\u255a", "+"),
                     ("\u255d", "+"), ("\u2560", "+"), ("\u2563", "+"),
                     ("\u2566", "+"), ("\u2569", "+"), ("\u256c", "+")):
        table[ord(ch)] = repl
    for name in glob.glob("*.tex"):
        try:
            with open(name, encoding="utf-8", errors="replace") as f:
                text = f.read()
        except OSError:
            continue
        if any(0x2500 <= ord(c) < 0x2580 for c in text):
            with open(name, "w", encoding="utf-8", newline=chr(10)) as f:
                f.write(text.translate(table))
            print("  sanitized box-drawing characters in", name, flush=True)

'''
    t = t.replace("def main():", func + "def main():", 1)
    t = t.replace("    engine_name, engine = find_engine()", "    sanitize_tex_files()" + chr(10) + "    engine_name, engine = find_engine()", 1)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("latexmk_lite patched with box-drawing sanitizer")
else:
    print("already patched")
