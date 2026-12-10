p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\tex-alt\bin\latexmk_lite.py"
t = open(p, encoding="utf-8").read()
if "unicode_normalize" not in t:
    old_start = t.find("def sanitize_tex_files():")
    old_end = t.find("def main():")
    new = '''def sanitize_tex_files():
    """[local native-Windows patch] make .tex files safe for the MiKTeX engine.

    - box-drawing characters (U+2500-257F, from tutorial console output) are
      replaced with ASCII approximations;
    - Unicode text is NFC-normalised and any leftover combining marks are
      removed (pdflatex chokes on e.g. U+0300).
    """
    import unicodedata
    box = {}
    for code in range(0x2500, 0x2580):
        box[code] = "+"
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
        box[ord(ch)] = repl
    combining = {code: None for code in range(0x0300, 0x0370)}
    for name in glob.glob("*.tex"):
        try:
            with open(name, encoding="utf-8", errors="replace") as f:
                text = f.read()
        except OSError:
            continue
        new_text = unicodedata.normalize("NFC", text)
        new_text = new_text.translate(box).translate(combining)
        if new_text != text:
            with open(name, "w", encoding="utf-8", newline=chr(10)) as f:
                f.write(new_text)
            print("  sanitized unicode in", name, flush=True)

'''
    t = t[:old_start] + new + t[old_end:]
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("sanitizer extended (NFC + combining marks)")
else:
    print("already")
